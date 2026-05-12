import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update HTML: Add audio button
html_old = """<button class="close-card" onclick="closeCard()">×</button>"""
html_new = """<button class="close-card" onclick="closeCard()">×</button>
        <button id="btn-audio" onclick="toggleAudio()" style="position: absolute; top: 20px; right: 60px; cursor: pointer; color: var(--text-sec); background: #f1f5f9; border: none; width: 30px; height: 30px; border-radius: 50%; font-size: 1rem; display: flex; align-items: center; justify-content: center; transition: all 0.2s;" title="Dengarkan Penjelasan">🔊</button>"""
content = content.replace(html_old, html_new)

# 2. Add CSS for playing animation
css_new = """    #btn-audio:hover { background: #e2e8f0; color: var(--accent); }
    #btn-audio.playing { background: var(--accent); color: #fff; animation: pulseAudio 1.5s infinite; }
    @keyframes pulseAudio {
      0% { box-shadow: 0 0 0 0 rgba(37, 99, 235, 0.4); }
      70% { box-shadow: 0 0 0 8px rgba(37, 99, 235, 0); }
      100% { box-shadow: 0 0 0 0 rgba(37, 99, 235, 0); }
    }
  </style>"""
content = content.replace("  </style>", css_new)

# 3. Add JS functions
js_code = """
    // Audio (TTS) Logic
    let currentUtterance = null;
    function toggleAudio() {
      if (window.speechSynthesis.speaking) {
        window.speechSynthesis.cancel();
        document.getElementById('btn-audio').classList.remove('playing');
        document.getElementById('btn-audio').textContent = '🔊';
        return;
      }
      
      const data = TOOTH_DATA[currentId];
      if (!data) return;
      
      let textToRead = `${data.nameID} atau ${data.nameEN}. `;
      textToRead += `${data.desc} `;
      textToRead += `Gambaran umum: ${data.overview} `;
      if(data.composition && data.composition.inorganic > 0) {
        textToRead += `Komposisi mineral: Inorganik ${data.composition.inorganic} persen, Organik ${data.composition.organic} persen, Air ${data.composition.water} persen. `;
      }
      if(data.struktur && data.struktur.length > 0) {
        textToRead += `Struktur mikro meliputi: ${data.struktur.join(', ')}. `;
      }
      if(data.klinis && data.klinis !== "-") {
        textToRead += `Aplikasi klinis: ${data.klinis}`;
      }
      
      // Clean up text for better TTS reading
      textToRead = textToRead.replace(//g, ' mikro ').replace(/\//g, ' atau ').replace(/mm2/g, ' milimeter persegi');

      currentUtterance = new SpeechSynthesisUtterance(textToRead);
      currentUtterance.lang = 'id-ID'; // Indonesian voice
      currentUtterance.rate = 0.95; // Slightly slower for learning
      currentUtterance.pitch = 1.0;
      
      currentUtterance.onend = () => {
        document.getElementById('btn-audio').classList.remove('playing');
        document.getElementById('btn-audio').textContent = '🔊';
      };
      
      document.getElementById('btn-audio').classList.add('playing');
      document.getElementById('btn-audio').textContent = '⏸️';
      
      window.speechSynthesis.speak(currentUtterance);
    }
    
    function stopAudio() {
      if (window.speechSynthesis) window.speechSynthesis.cancel();
      const btn = document.getElementById('btn-audio');
      if(btn) {
        btn.classList.remove('playing');
        btn.textContent = '🔊';
      }
    }
"""
content = content.replace("// UI LOGIC", js_code + "\n    // UI LOGIC")

# 4. Hook stopAudio into closeCard and selectStructure
content = content.replace("function closeCard() {", "function closeCard() {\n      stopAudio();")
content = content.replace("function selectStructure(id) {", "function selectStructure(id) {\n      stopAudio();")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Added TTS Audio feature.")
