import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

new_tooth_data = '''const toothData = {
  enamel: {
    id: "enamel",
    nameID: "Email (Enamel)",
    nameEN: "Enamel",
    color: "var(--enamel)",
    textColor: "#000",
    description: "Lapisan terluar gigi yang terbentuk oleh ameloblast dari sel ektoderm. Merupakan jaringan aseluler yang termineralisasi, melingkupi mahkota anatomis gigi, dan menempel pada DEJ (Dentinoenamel Junction).",
    composition: [
      "Komponen inorganik 95-98% (hidroksiapatit 90-92% by volume)",
      "Komponen organik 1-2% (keratin, protein, acid mucopolysaccharides)",
      "Air 4-12%"
    ],
    keyFacts: [
      "Dibentuk oleh sel ameloblast (ektoderm)",
      "Bersifat getas dan tahan terhadap wear (abrasi)",
      "Membran semipermeable",
      "TIDAK dapat meregenerasi diri sendiri",
      "Tebal di oklusal/incisal, menipis di area CEJ",
      "Warna kekuningan = lebih terkalsifikasi; abu-abu = kurang terkalsifikasi"
    ],
    microstructure: [
      "Enamel Rods: 5-12 juta/gigi, diameter 4-8µm, bentuk hexagonal",
      "Striae of Retzius: garis pertumbuhan inkremental email",
      "Perikymata: manifestasi eksternal Striae of Retzius",
      "Hunter-Schreger Bands: pola alternasi arah enamel rods",
      "Gnarled Enamel: enamel rods yang berjalin di daerah servikal dan oklusal",
      "Enamel Tufts & Lamellae: struktur di DEJ"
    ]
  },
  dentin: {
    id: "dentin",
    nameID: "Dentin",
    nameEN: "Dentin",
    color: "var(--dentin)",
    textColor: "#000",
    description: "Lapisan di bawah email, berasal dari sel odontoblast (mesenkim). Dibentuk sepanjang hidup dan sangat permeabel karena mengandung jutaan tubulus dentin.",
    composition: [
      "Komponen inorganik 70% (hidroksiapatit)",
      "Komponen organik 20% (kolagen Type I, III, V + protein non-kolagen)",
      "Air 10% by weight / 22% by volume"
    ],
    keyFacts: [
      "Dibentuk oleh sel odontoblast sepanjang hidup",
      "Jumlah tubulus: 30.000/mm² (15.000 di DEJ, >65.000 dekat pulpa)",
      "Diameter tubulus: 0,5-0,9µm di DEJ, 2-3µm di permukaan pulpa",
      "Bersifat elastis dan viskoelastik -> mencegah fraktur email",
      "Predentin: matriks organik yang belum termineralisasi (10-50µm)"
    ],
    types: [
      "Dentin Primer: terbentuk sempurna 3 tahun setelah erupsi, tubular & teratur",
      "Dentin Sekunder: fisiologis, terbentuk setelah pembentukan akar selesai, ireguler",
      "Dentin Tersier (Reparatif): respons terhadap stimulus (karies, abrasi, trauma)",
      "Mantle Dentin: langsung di bawah email, ketebalan 80-100 mikron",
      "Circumpulpal Dentin: memberi bentuk pada kamar pulpa",
      "Peritubular Dentin: melapisi tubulus, mineralisasi tinggi",
      "Intertubular Dentin: di antara tubulus, kolagen tinggi"
    ],
    functions: [
      "Sensitivitas: " + "Dentin sensitif terhadap rangsang thermal, evaporatif, mekanis, hidrostatik & kemo-osmotik melalui teori hidrodinamik (pergerakan cairan dalam tubulus). Rangsang dingin/evaporatif -> cairan bergerak ke luar. Rangsang panas/mekanis -> cairan bergerak ke dalam pulpa."
    ]
  },
  pulpa: {
    id: "pulpa",
    nameID: "Pulpa",
    nameEN: "Dental Pulp",
    color: "var(--pulpa)",
    textColor: "#fff",
    description: "Jaringan lunak di inti gigi, terletak di tengah dikelilingi dentin. Mengandung pembuluh darah, saraf, dan sel-sel yang penting untuk vitalitas gigi.",
    composition: [
      "Sel: odontoblas, fibroblas, makrofag, limfosit, sel mesenkim",
      "Pembuluh darah: arteriole, kapiler, venule",
      "Saraf: serabut A-delta (bermielin) dan serabut C (tanpa mielin)",
      "Matriks: serabut retikular & kolagen Type I dan III",
      "Ground substance: medium nutrisi sel"
    ],
    zones: [
      "Lapisan Odontoblas: sel kolumnar di mahkota, kuboid di akar",
      "Cell-free Zone of Weil: 40µm, bebas sel, dilewati kapiler & saraf",
      "Cell-rich Zone of Hölh: fibroblas lebih banyak, cadangan odontoblas",
      "Pulp Core/Proper: pusat pulpa, pembuluh darah & saraf utama"
    ],
    functions: [
      "Formatif: pembentukan dentin primer, sekunder, tersier",
      "Nutritif: menyuplai oksigen & nutrien lewat sirkulasi darah",
      "Protektif: membentuk dentin tersier sebagai respons stimulus",
      "Defensif: respons imunologis melawan invasi mikroorganisme",
      "Sensatif: mentransmisi sensasi nyeri via serabut Aδ (tajam) & C (tumpul)"
    ],
    anatomy: [
      "Pulp Chamber (Kamar Pulpa): di mahkota, berisi pulp horns/tanduk pulpa",
      "Root Canal (Saluran Akar): dari orifis sampai foramen apikal",
      "Apical Foramen: lubang utama masuk/keluar pembuluh darah & saraf (0,3-0,6mm)",
      "Accessory/Lateral Canals: menghubungkan pulpa ke ligamentum periodontal",
      "Saraf Aδ: bermielin, nyeri tajam/menusuk, ambang stimulasi rendah",
      "Saraf C: tanpa mielin, nyeri terbakar/berdenyut, di seluruh pulpa"
    ],
    keyFacts: [
      "Terdiri dari saraf bermielin dan tidak bermielin",
      "Menyediakan nutrisi untuk gigi",
      "Merupakan jaringan hidup satu-satunya di dalam gigi"
    ]
  },
  cementum: {
    id: "cementum",
    nameID: "Sementum",
    nameEN: "Cementum",
    color: "var(--cementum)",
    textColor: "#000",
    description: "Lapisan tipis jaringan keras yang melapisi permukaan akar gigi. Berfungsi sebagai tempat perlekatan ligamentum periodontal.",
    composition: [
      "Komponen inorganik 45-50%",
      "Komponen organik 50-55%",
      "Lebih lunak dari dentin"
    ],
    keyFacts: [
      "Melapisi seluruh permukaan akar gigi",
      "Tempat perlekatan serat Sharpey (ligamentum periodontal)",
      "CEJ: batas pertemuan sementum dan email di leher gigi",
      "Granular layer of Tomes: lapisan di bawah permukaan dentin area akar"
    ]
  },
  mahkota: {
    id: "mahkota",
    nameID: "Mahkota (Crown)",
    nameEN: "Crown",
    color: "var(--crown)",
    textColor: "#000",
    description: "Bagian gigi yang terlihat di atas gingiva (gusi). Dilapisi oleh email di luarnya dan mengandung dentin serta kamar pulpa di dalamnya.",
    composition: [],
    keyFacts: [
      "Terdiri dari lapisan: Email -> Dentin -> Kamar Pulpa",
      "Bagian-bagian: Apical, Middle, Cervical (secara vertikal)",
      "Bagian-bagian: Mesial, Middle, Distal (secara horizontal)",
      "Gigi anterior: Incisal di bagian atas",
      "Gigi posterior: Occlusal + Cusp/Tonjol di bagian atas",
      "Pit dan Fissure: celah di permukaan oklusal yang rentan karies"
    ]
  },
  akar: {
    id: "akar",
    nameID: "Akar (Root)",
    nameEN: "Root",
    color: "var(--root)",
    textColor: "#000",
    description: "Bagian gigi yang tertanam dalam tulang alveolar, dilapisi sementum. Berisi saluran akar yang merupakan lanjutan dari kamar pulpa.",
    composition: [],
    keyFacts: [
      "Dilapisi sementum di luarnya",
      "Berisi saluran akar (radicular pulp)",
      "Terhubung ke tulang alveolar melalui ligamentum periodontal",
      "Apical foramen di ujung akar: tempat masuk pembuluh darah & saraf",
      "Satu gigi bisa memiliki 1-3 akar tergantung jenis giginya",
      "Gigi anterior: 1 akar; Premolar: 1-2 akar; Molar: 2-3 akar"
    ]
  }
};'''

new_open_panel = '''function openPanel(id) {
      // Toggle visibility
      document.getElementById('default-message').style.display = 'none';
      document.getElementById('detail-content').style.display = 'block';

      // Reset Tabs to first
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
      document.querySelector('.tab-btn[data-tab="tab-desc"]').classList.add('active');
      document.getElementById('tab-desc').classList.add('active');

      // 3.1 Update Progress tracker
      exploredLayers.add(id);
      const progItem = document.getElementById('prog-' + id);
      if(progItem && !progItem.classList.contains('completed')) {
        progItem.classList.add('completed');
        progItem.querySelector('.icon').textContent = '✅';
      }
      if(exploredLayers.size === 6) {
        document.getElementById('progress-complete').style.display = 'block';
      }

      // 3.2 Populate content
      const data = toothData[id];
      const badge = document.getElementById('layer-badge');
      badge.textContent = data.nameID;
      badge.style.backgroundColor = data.color;
      badge.style.color = data.textColor;
      
      document.getElementById('layer-name').textContent = data.nameID;
      document.getElementById('layer-en').textContent = data.nameEN;
      
      // Tab 1: Desc & Comp
      document.getElementById('layer-desc').textContent = data.description;
      if(data.composition && data.composition.length > 0) {
        document.getElementById('layer-comp').innerHTML = data.composition.map(c => <li></li>).join('');
        document.getElementById('layer-comp').previousElementSibling.style.display = 'block';
      } else {
        document.getElementById('layer-comp').innerHTML = '';
        document.getElementById('layer-comp').previousElementSibling.style.display = 'none';
      }

      // Tab 2: Facts
      if(data.keyFacts) {
        const factsHtml = data.keyFacts.map((f, i) => <li></li>).join('');
        document.getElementById('layer-facts').innerHTML = factsHtml;
      }

      // Tab 3: Details
      let detailsHtml = '';
      const extras = ['microstructure', 'types', 'zones', 'functions', 'anatomy'];
      extras.forEach(key => {
        if(data[key] && data[key].length > 0) {
          detailsHtml += <div class="detail-section"><h4>:</h4><ul class="layer-extra-list">;
          data[key].forEach(item => { detailsHtml += <li></li>; });
          detailsHtml += </ul></div>;
        }
      });
      document.getElementById('layer-extra').innerHTML = detailsHtml || '<p>Tidak ada detail tambahan.</p>';

      // Tab 4: Mini Quiz
      const relatedQuestions = allQuestions.filter(q => q.tag === id);
      if(relatedQuestions.length > 0) {
        const randQ = relatedQuestions[Math.floor(Math.random() * relatedQuestions.length)];
        document.getElementById('mini-quiz-q').textContent = randQ.q;
        const optsHtml = randQ.options.map((opt, i) => 
          <button class="quiz-option" onclick="checkMiniAns(, , this)"></button>
        ).join('');
        document.getElementById('mini-quiz-opts').innerHTML = optsHtml;
        document.getElementById('mini-quiz-feedback').textContent = '';
      } else {
        document.getElementById('mini-quiz-q').textContent = 'Belum ada kuis untuk bagian ini.';
        document.getElementById('mini-quiz-opts').innerHTML = '';
        document.getElementById('mini-quiz-feedback').textContent = '';
      }
      
      // Stop ongoing speech
      if(window.speechSynthesis) window.speechSynthesis.cancel();
    }
    
    // Tab Switching Logic
    document.querySelectorAll('.tab-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById(btn.getAttribute('data-tab')).classList.add('active');
      });
    });

    window.checkMiniAns = function(correctIdx, selectedIdx, btnElem) {
      if(correctIdx === selectedIdx) {
        btnElem.style.backgroundColor = '#10b981';
        btnElem.style.color = '#fff';
        document.getElementById('mini-quiz-feedback').textContent = 'Benar! 🎉';
        document.getElementById('mini-quiz-feedback').style.color = '#10b981';
      } else {
        btnElem.style.backgroundColor = '#ef4444';
        btnElem.style.color = '#fff';
        document.getElementById('mini-quiz-feedback').textContent = 'Salah, coba lagi.';
        document.getElementById('mini-quiz-feedback').style.color = '#ef4444';
      }
    };'''

new_quiz_logic = '''// 5. Quiz Logic & Comparison Table
    const allQuestions = [
      { q: "Sel apa yang membentuk email?", options: ["ameloblast", "odontoblas", "fibroblas", "sementoblas"], ans: 0, tag: "enamel" },
      { q: "Berapa % kandungan inorganik email?", options: ["95-98%", "70%", "45-50%", "80%"], ans: 0, tag: "enamel" },
      { q: "Email TIDAK bisa apa?", options: ["beregenerasi", "melindungi gigi", "menyerap mineral", "berfungsi sebagai pelindung"], ans: 0, tag: "enamel" },
      { q: "Sel apa yang membentuk dentin?", options: ["odontoblas", "ameloblast", "fibroblas", "osteoblas"], ans: 0, tag: "dentin" },
      { q: "Teori apa yang menjelaskan sensitivitas dentin?", options: ["Hidrodinamik", "Osmotik", "Difusi", "Kapiler"], ans: 0, tag: "dentin" },
      { q: "Lapisan pulpa yang bebas sel disebut?", options: ["Cell-free zone of Weil", "Zone of Hölh", "Predentin", "Mantle dentin"], ans: 0, tag: "pulpa" },
      { q: "Serabut saraf apa yang menghasilkan nyeri tajam & menusuk?", options: ["A-delta", "Serabut C", "Serabut B", "Serabut D"], ans: 0, tag: "pulpa" },
      { q: "Dentin tersier terbentuk karena?", options: ["Stimulus/trauma", "Proses normal", "Saat gigi erupsi", "Defisiensi vitamin"], ans: 0, tag: "dentin" },
      { q: "Bagian mana yang menghubungkan pulpa ke ligamentum periodontal?", options: ["Accessory canal", "Foramen apikal", "Root canal", "DEJ"], ans: 0, tag: "pulpa" },
      { q: "Cementoenamel Junction (CEJ) adalah?", options: ["batas email dan sementum", "batas dentin dan pulpa", "batas dentin dan email", "batas pulpa dan akar"], ans: 0, tag: "cementum" }
    ];
    
    let currentQuestions = [];
    let currentQ = 0;
    let score = 0;
    
    const btnOpenQuiz = document.getElementById('btn-open-quiz');
    const modalQuiz = document.getElementById('quiz-modal');
    const btnCloseQuiz = document.getElementById('btn-close-quiz');
    const btnNextQuiz = document.getElementById('btn-next-quiz');

    // Comparison modal
    const btnOpenComp = document.getElementById('btn-open-comp');
    const modalComp = document.getElementById('comparison-modal');
    const btnCloseComp = document.getElementById('btn-close-comp');

    if(btnOpenComp) {
      btnOpenComp.addEventListener('click', () => modalComp.style.opacity = '1');
      btnOpenComp.addEventListener('click', () => modalComp.style.pointerEvents = 'auto');
    }
    if(btnCloseComp) {
      btnCloseComp.addEventListener('click', () => modalComp.style.opacity = '0');
      btnCloseComp.addEventListener('click', () => modalComp.style.pointerEvents = 'none');
    }

    btnOpenQuiz.addEventListener('click', () => {
      // Shuffle and pick 5
      currentQuestions = [...allQuestions].sort(() => 0.5 - Math.random()).slice(0, 5);
      currentQ = 0;
      score = 0;
      showQuestion();
      modalQuiz.classList.add('active');
    });

    btnCloseQuiz.addEventListener('click', () => {
      modalQuiz.classList.remove('active');
    });

    function showQuestion() {
      if(currentQ >= currentQuestions.length) {
        document.getElementById('quiz-q').innerHTML = Kuis Selesai! 🎉<br>Skor Akhir Anda:  dari ;
        document.getElementById('quiz-opts').innerHTML = '';
        document.getElementById('quiz-feedback').textContent = '';
        btnNextQuiz.style.display = 'none';
        return;
      }
      
      const q = currentQuestions[currentQ];
      document.getElementById('quiz-q').textContent = Pertanyaan /: ;
      
      const optsContainer = document.getElementById('quiz-opts');
      optsContainer.innerHTML = '';
      
      q.options.forEach((opt, index) => {
        const btn = document.createElement('button');
        btn.className = 'quiz-option';
        btn.textContent = opt;
        btn.onclick = () => selectAnswer(index, btn);
        optsContainer.appendChild(btn);
      });
      
      document.getElementById('quiz-feedback').textContent = '';
      btnNextQuiz.style.display = 'none';
    }

    function selectAnswer(selectedIndex, btnElement) {
      const q = currentQuestions[currentQ];
      const allBtns = document.querySelectorAll('.quiz-option');
      allBtns.forEach(b => b.disabled = true);
      
      if(selectedIndex === q.ans) {
        btnElement.style.backgroundColor = 'rgba(16, 185, 129, 0.2)';
        btnElement.style.borderColor = '#10b981';
        document.getElementById('quiz-feedback').textContent = 'Benar!';
        document.getElementById('quiz-feedback').style.color = '#10b981';
        score++;
      } else {
        btnElement.style.backgroundColor = 'rgba(239, 68, 68, 0.2)';
        btnElement.style.borderColor = '#ef4444';
        allBtns[q.ans].style.backgroundColor = 'rgba(16, 185, 129, 0.2)';
        allBtns[q.ans].style.borderColor = '#10b981';
        document.getElementById('quiz-feedback').textContent = 'Salah!';
        document.getElementById('quiz-feedback').style.color = '#ef4444';
      }
      
      btnNextQuiz.style.display = 'block';
    }'''

content = re.sub(r'const toothData = \{.*?\n    \};\n', new_tooth_data + "\n", content, flags=re.DOTALL)
content = re.sub(r'function openPanel\(id\) \{.*?if\(window\.speechSynthesis\) window\.speechSynthesis\.cancel\(\);\n    \}', new_open_panel, content, flags=re.DOTALL)
content = re.sub(r'// 5\. Quiz Logic.*?(?=</script>)', new_quiz_logic + "\n  ", content, flags=re.DOTALL)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)
print("Updated Javascript successfully.")
