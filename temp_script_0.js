
    // TOOTH DATA STRUCTURE
    const TOOTH_DATA = {
      enamel: {
        id: "enamel", nameID: "Email", nameEN: "Enamel", origin: "Ektoderm (Ameloblas)",
        composition: { inorganic: 96, organic: 2, water: 4 },
        desc: "Jaringan aseluler yang termineralisasi melingkupi mahkota anatomis. Merupakan jaringan terkeras dalam tubuh manusia.",
        overview: "Lapisan terluar mahkota gigi. Ketebalan bervariasi: paling tebal di ujung cusp/incisal (hingga 2.5mm) dan menipis di area semento-enamel junction (CEJ).",
        struktur: ["Enamel Rods/Prisms: 5-12 juta per gigi, diameter 4-8µm", "Striae of Retzius: Garis pertumbuhan inkremental", "Perikymata: Manifestasi eksternal striae of retzius", "Hunter-Schreger Bands: Pola pita gelap terang", "Gnarled Enamel: Rods yang berjalin kompleks"],
        klinis: "Karies gigi sering bermula di Pit & Fissure (celah sempit di oklusal). Warna email bervariasi dari kekuningan (termineralisasi baik) hingga abu-abu."
      },
      dentin: {
        id: "dentin", nameID: "Dentin", nameEN: "Dentin", origin: "Mesenkim (Odontoblas)",
        composition: { inorganic: 70, organic: 20, water: 10 },
        desc: "Jaringan penyusun utama gigi yang berada di bawah email dan sementum.",
        overview: "Sangat permeabel karena mengandung tubulus dentin (30.000/mm²). Dibentuk secara terus menerus sepanjang hidup.",
        struktur: ["Mantle Dentin: Lapisan terluar", "Circumpulpal Dentin: Lapisan utama", "Dentin Primer: Terbentuk sblm erupsi", "Dentin Sekunder: Fisiologis setelah erupsi", "Dentin Tersier (Reparatif): Respons terhadap trauma"],
        klinis: "Teori Hidrodinamik Sensitivitas: Pergerakan cairan di dalam tubulus dentin memicu respons saraf pada pulpa saat terkena rangsang dingin/panas."
      },
      pulpa: {
        id: "pulpa", nameID: "Pulpa", nameEN: "Dental Pulp", origin: "Mesenkim",
        composition: { inorganic: 0, organic: 25, water: 75 },
        desc: "Jaringan lunak di tengah gigi yang berisi pembuluh darah dan saraf.",
        overview: "Lapisan dari luar ke dalam: Lapisan Odontoblas, Cell-free zone of Weil, Cell-rich zone of Hölh, dan Pulp Core.",
        struktur: ["Pulp Chamber (Kamar Pulpa)", "Pulp Horns (Tanduk Pulpa)", "Root Canal (Saluran Akar)", "Apical Foramen"],
        klinis: "Fungsi utama: Formatif (membentuk dentin), Nutritif, Protektif, Defensif (imun), Sensatif (saraf A-delta dan C)."
      },
      cementum: {
        id: "cementum", nameID: "Sementum", nameEN: "Cementum", origin: "Mesenkim (Sementoblas)",
        composition: { inorganic: 45, organic: 50, water: 5 },
        desc: "Lapisan jaringan keras tipis yang menutupi akar gigi.",
        overview: "Fungsi utama adalah memberikan tempat perlekatan bagi serat kolagen Ligamentum Periodontal (Serat Sharpey).",
        struktur: ["Sementum Aseluler (Primer): Di 1/3 servikal", "Sementum Seluler (Sekunder): Di 1/3 apikal", "Serat Sharpey"],
        klinis: "Dapat terus terbentuk sepanjang hidup untuk mengkompensasi keausan oklusal."
      },
      ligament: {
        id: "ligament", nameID: "Ligamentum Periodontal", nameEN: "PDL", origin: "Mesenkim",
        composition: { inorganic: 0, organic: 40, water: 60 },
        desc: "Jaringan ikat khusus yang menghubungkan akar gigi ke tulang alveolar.",
        overview: "Bertindak sebagai 'shock absorber' (peredam kejut) saat mengunyah.",
        struktur: ["Serat Oblique (terbanyak)", "Serat Horizontal", "Serat Apikal", "Serat Transseptal"],
        klinis: "Mendeteksi tekanan saat mengunyah berkat ujung saraf propioseptif."
      },
      alveolar: {
        id: "alveolar", nameID: "Tulang Alveolar", nameEN: "Alveolar Bone", origin: "Mesenkim",
        composition: { inorganic: 65, organic: 25, water: 10 },
        desc: "Bagian dari tulang rahang yang mengelilingi dan menopang akar gigi.",
        overview: "Struktur yang sangat dinamis, dapat mengalami resorpsi (hilang) jika gigi dicabut.",
        struktur: ["Cribriform plate (Lamina Dura)", "Spongy Bone (Trabecular)", "Cortical Plate"],
        klinis: "Tampak sebagai garis radio-opak putih (Lamina Dura) pada foto Rontgen X-Ray."
      },
      gingiva: {
        id: "gingiva", nameID: "Gingiva (Gusi)", nameEN: "Gingiva", origin: "Ektoderm & Mesenkim",
        composition: { inorganic: 0, organic: 30, water: 70 },
        desc: "Jaringan mukosa yang menutupi tulang rahang dan mengelilingi leher gigi.",
        overview: "Gingiva sehat berwarna merah muda (coral pink), tidak berdarah saat sikat gigi.",
        struktur: ["Marginal Gingiva (Free gingiva)", "Attached Gingiva", "Interdental Papilla"],
        klinis: "Gingivitis: Peradangan gusi akibat plak."
      },
      mahkota: {
        id: "mahkota", nameID: "Mahkota (Crown)", nameEN: "Crown", origin: "-", composition: { inorganic: 0, organic: 0, water: 0 },
        desc: "Bagian gigi yang terlihat di rongga mulut, dilapisi email.",
        overview: "Terdiri dari email di luar, dentin di tengah, dan ruang pulpa di dalam.",
        struktur: ["Cusp (Tonjolan)", "Fossa (Cekungan)", "Groove"], klinis: "-"
      },
      akar: {
        id: "akar", nameID: "Akar (Root)", nameEN: "Root", origin: "-", composition: { inorganic: 0, organic: 0, water: 0 },
        desc: "Bagian gigi yang tertanam dalam tulang.",
        overview: "Dilapisi sementum.",
        struktur: ["Apex (Ujung Akar)", "Bifurkasi (Cabang)"], klinis: "-"
      },
      cej: {
        id: "cej", nameID: "Cementoenamel Junction", nameEN: "CEJ", origin: "-", composition: { inorganic: 0, organic: 0, water: 0 },
        desc: "Garis batas bertemunya email dan sementum.",
        overview: "Sering menjadi area sensitif jika gusi turun (resesi).",
        struktur: [], klinis: "Hipersensitivitas Dentin."
      }
    };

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
      textToRead = textToRead.replace(/mm2/g, ' milimeter persegi');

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

    // UI LOGIC
    let currentId = null;
    const svgContainer = document.getElementById('svg-container');
    const svg = document.querySelector('.tooth-svg');

    

    // SVG Interactions
    document.querySelectorAll('.tooth-zone').forEach(zone => {
      zone.addEventListener('click', () => selectStructure(zone.id.replace('svg-', '')));
    });

    
    

function selectStructure(id) {
      stopAudio();
      if(!TOOTH_DATA[id]) return;
      currentId = id;
      
      // Save progress
      let progress = JSON.parse(localStorage.getItem('tooth_progress') || '[]');
      if(!progress.includes(id)) {
        progress.push(id);
        localStorage.setItem('tooth_progress', JSON.stringify(progress));
        updateProgressUI();
      }
      
      // Update UI selection
      
      
      
      document.querySelectorAll('.tooth-zone').forEach(z => {
        z.classList.remove('active');
        z.classList.add('dimmed');
      });
      document.querySelectorAll('.label-group').forEach(l => l.classList.remove('active'));
      
      const svgEl = document.getElementById('svg-' + id);
      if(svgEl) {
        svgEl.classList.add('active');
        svgEl.classList.remove('dimmed');
      }
      
      const labelEl = document.getElementById('label-' + id);
      if(labelEl) labelEl.classList.add('active');

      // Populate Card
      const data = TOOTH_DATA[id];
      document.getElementById('card-origin').textContent = data.origin.toUpperCase();
      document.getElementById('card-title').textContent = `${data.nameID} (${data.nameEN})`;
      
      let html = `<p style="font-size:1.05rem; color:#334155; line-height:1.6; margin-bottom: 20px;">${data.desc}</p>`;
      
      if(data.composition && (data.composition.inorganic > 0 || data.composition.organic > 0 || data.composition.water > 0)) {
        html += `<h3 style="color:#1e293b; margin-bottom:15px; font-size:1.1rem; border-top: 1px solid #e2e8f0; padding-top: 15px;">Komposisi Mineral</h3>`;
        html += `<div style="margin-bottom:20px;">
          <div style="display:flex; justify-content:space-between; margin-bottom:6px; font-size:0.9rem; font-weight:600; color:#475569;"><span>Inorganik (Mineral)</span><span style="color:#2563eb;">${data.composition.inorganic}%</span></div>
          <div style="width:100%; background:#e2e8f0; height:8px; border-radius:4px; margin-bottom:15px;"><div style="width:${data.composition.inorganic}%; background:linear-gradient(90deg, #3b82f6, #2563eb); height:100%; border-radius:4px;"></div></div>
          
          <div style="display:flex; justify-content:space-between; margin-bottom:6px; font-size:0.9rem; font-weight:600; color:#475569;"><span>Organik</span><span style="color:#10b981;">${data.composition.organic}%</span></div>
          <div style="width:100%; background:#e2e8f0; height:8px; border-radius:4px; margin-bottom:15px;"><div style="width:${data.composition.organic}%; background:linear-gradient(90deg, #10b981, #059669); height:100%; border-radius:4px;"></div></div>
          
          <div style="display:flex; justify-content:space-between; margin-bottom:6px; font-size:0.9rem; font-weight:600; color:#475569;"><span>Air</span><span style="color:#0ea5e9;">${data.composition.water}%</span></div>
          <div style="width:100%; background:#e2e8f0; height:8px; border-radius:4px; margin-bottom:15px;"><div style="width:${data.composition.water}%; background:linear-gradient(90deg, #0ea5e9, #0284c7); height:100%; border-radius:4px;"></div></div>
        </div>`;
      }
      
      html += `<h3 style="color:#1e293b; margin-bottom:10px; font-size:1.1rem; border-top: 1px solid #e2e8f0; padding-top: 15px;">Gambaran Umum</h3>
               <p style="color:#475569; line-height:1.6; font-size:0.95rem; margin-bottom: 20px;">${data.overview}</p>`;
      
      if(data.struktur && data.struktur.length > 0) {
        const strList = data.struktur.map(s => `<li style="margin-bottom:6px;">${s}</li>`).join('');
        html += `<h3 style="color:#1e293b; margin-bottom:10px; font-size:1.1rem; border-top: 1px solid #e2e8f0; padding-top: 15px;">Struktur Mikro</h3>
                 <ul style="padding-left:20px; line-height:1.6; color:#475569; font-size:0.95rem; margin-bottom: 20px;">${strList}</ul>`;
      }
      
      if(data.klinis && data.klinis !== "-") {
        html += `<h3 style="color:#1e293b; margin-bottom:10px; font-size:1.1rem; border-top: 1px solid #e2e8f0; padding-top: 15px;">Aplikasi Klinis</h3>
                 <div style="background:#f1f5f9; padding:15px; border-radius:10px; border-left:4px solid #2563eb;">
                   <p style="color:#334155; line-height:1.6; font-size:0.95rem;">${data.klinis}</p>
                 </div>`;
      }
      
      document.getElementById('card-full-content').innerHTML = html;
      
      document.getElementById('detail-card').classList.add('active');
      document.getElementById('svg-container').classList.add('shifted');
      // Scroll to top when opening a new one
      document.getElementById('detail-card').scrollTop = 0;
    }

    function closeCard() {
      stopAudio();
      document.getElementById('detail-card').classList.remove('active');
      document.getElementById('svg-container').classList.remove('shifted');
      document.querySelectorAll('.tooth-zone').forEach(z => z.classList.remove('dimmed', 'active'));
      
      document.querySelectorAll('.label-group').forEach(l => l.classList.remove('active'));
    }

// Quiz Logic
    const QUIZ_DATA = [
      { q: "Berapa persen kandungan mineral inorganik pada email?", opts: ["70%", "96%", "45%", "25%"], ans: 1 },
      { q: "Sel apakah yang membentuk dentin?", opts: ["Ameloblas", "Sementoblas", "Odontoblas", "Fibroblas"], ans: 2 },
      { q: "Lapisan apa yang memisahkan email dan dentin?", opts: ["Periodontal Ligament", "CEJ", "Pulp Chamber", "DEJ"], ans: 3 },
      { q: "Jaringan apa yang bertindak sebagai 'peredam kejut' saat mengunyah?", opts: ["Sementum", "Dentin", "Ligamentum Periodontal", "Tulang Alveolar"], ans: 2 },
      { q: "Dentin tipe apakah yang terbentuk sebagai respons terhadap trauma?", opts: ["Dentin Primer", "Mantle Dentin", "Dentin Sekunder", "Dentin Tersier (Reparatif)"], ans: 3 },
      { q: "Bagian akar gigi dilapisi oleh jaringan keras tipis bernama?", opts: ["Email", "Sementum", "Pulpa", "Dentin"], ans: 1 },
      { q: "Serabut saraf A-delta pada pulpa mengirimkan sensasi nyeri yang bersifat?", opts: ["Tumpul/Berdenyut", "Tajam/Menusuk", "Panas", "Gatal"], ans: 1 },
      { q: "Apa sel utama pembentuk jaringan email?", opts: ["Odontoblas", "Osteoblas", "Ameloblas", "Sementoblas"], ans: 2 },
      { q: "Dimanakah pembuluh darah dan saraf utama memasuki gigi?", opts: ["Apical Foramen", "CEJ", "Pulp Horn", "Gingival Sulcus"], ans: 0 },
      { q: "Apa penyusun anorganik utama dari email dan dentin?", opts: ["Kalsium Karbonat", "Kolagen", "Hidroksiapatit", "Fluoride"], ans: 2 }
    ];
    let qIdx = 0, qScore = 0;

    function openQuiz() {
      document.getElementById('quiz-overlay').classList.add('active');
      qIdx = 0; qScore = 0;
      document.getElementById('quiz-container').style.display = 'block';
      document.getElementById('quiz-result').style.display = 'none';
      renderQuiz();
    }
    
    function closeQuiz() { document.getElementById('quiz-overlay').classList.remove('active'); }

    function renderQuiz() {
      if(qIdx >= QUIZ_DATA.length) {
        document.getElementById('quiz-container').style.display = 'none';
        document.getElementById('quiz-result').style.display = 'block';
        document.getElementById('quiz-score').textContent = `${qScore} / ${QUIZ_DATA.length}`;
        return;
      }
      const data = QUIZ_DATA[qIdx];
      document.getElementById('quiz-q').textContent = `${qIdx+1}. ${data.q}`;
      document.getElementById('quiz-feedback').textContent = '';
      document.getElementById('quiz-next').style.display = 'none';
      
      const optsHtml = data.opts.map((opt, i) => `
        <button class="btn-primary" style="background:#f1f5f9; color:#1e293b; border:1px solid #cbd5e1; text-align:left; box-shadow:none; padding:15px 20px; font-weight:500;" onclick="checkAns(${i}, this)">${opt}</button>
      `).join('');
      document.getElementById('quiz-options').innerHTML = optsHtml;
    }

    function checkAns(selected, btn) {
      const data = QUIZ_DATA[qIdx];
      const buttons = document.getElementById('quiz-options').querySelectorAll('button');
      buttons.forEach(b => b.disabled = true);
      
      if(selected === data.ans) {
        btn.style.background = '#10b981'; btn.style.color = 'white'; btn.style.borderColor = '#10b981';
        document.getElementById('quiz-feedback').textContent = "Jawaban Benar! ✓";
        document.getElementById('quiz-feedback').style.color = '#10b981';
        qScore++;
      } else {
        btn.style.background = '#ef4444'; btn.style.color = 'white'; btn.style.borderColor = '#ef4444';
        buttons[data.ans].style.background = '#10b981'; buttons[data.ans].style.color = 'white'; buttons[data.ans].style.borderColor = '#10b981';
        document.getElementById('quiz-feedback').textContent = "Jawaban Salah! ✕";
        document.getElementById('quiz-feedback').style.color = '#ef4444';
      }
      document.getElementById('quiz-next').style.display = 'block';
    }

    function nextQuiz() { qIdx++; renderQuiz(); }
  