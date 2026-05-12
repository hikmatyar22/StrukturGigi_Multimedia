import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace the entire <svg class="tooth-svg"> block
new_svg = """
          <svg class="tooth-svg" viewBox="0 0 1200 800" xmlns="http://www.w3.org/2000/svg">
            <!-- Gambar Referensi (Pastikan file bernama gigi-3d.png atau ubah nama di href ini) -->
            <image href="gigi-3d.png" width="1200" height="800" x="0" y="0" preserveAspectRatio="xMidYMid slice" />

            <!-- ================= INVISIBLE HITBOXES (ZONA KLIK) ================= -->
            <!-- Catatan: Koordinat poligon ini adalah perkiraan posisi dari gambar. 
                 Poligon ini transparan, namun akan menyala saat di-hover -->
            
            <style>
              .hitbox {
                fill: transparent;
                cursor: pointer;
                transition: fill 0.3s ease;
              }
              .hitbox:hover, .hitbox.active {
                fill: rgba(79, 156, 249, 0.4); /* Highlight biru transparan saat disorot/diklik */
              }
            </style>

            <!-- Mahkota / Enamel (Bagian atas putih pada gigi tengah) -->
            <polygon id="svg-enamel" class="tooth-zone hitbox" data-id="enamel" onclick="selectStructure('enamel')" 
                     points="500,250 600,250 630,300 580,350 480,350 450,300" />

            <!-- Dentin (Lapisan kuning di bawah email) -->
            <polygon id="svg-dentin" class="tooth-zone hitbox" data-id="dentin" onclick="selectStructure('dentin')" 
                     points="480,350 580,350 600,450 560,550 500,550 460,450" />

            <!-- Pulpa (Kamar pulpa merah di tengah) -->
            <polygon id="svg-pulpa" class="tooth-zone hitbox" data-id="pulpa" onclick="selectStructure('pulpa')" 
                     points="500,380 560,380 570,450 540,500 520,500 490,450" />

            <!-- Saraf & Pembuluh Darah Akar (Saluran akar) -->
            <polygon id="svg-akar" class="tooth-zone hitbox" data-id="akar" onclick="selectStructure('akar')" 
                     points="520,500 540,500 560,650 500,650" />

            <!-- Sementum (Tepi luar akar) -->
            <polygon id="svg-cementum" class="tooth-zone hitbox" data-id="cementum" onclick="selectStructure('cementum')" 
                     points="450,450 460,450 500,550 500,650 480,650 460,550" />

            <!-- Ligamentum Periodontal (Lapisan di luar sementum) -->
            <polygon id="svg-ligament" class="tooth-zone hitbox" data-id="ligament" onclick="selectStructure('ligament')" 
                     points="430,450 450,450 460,550 480,650 450,650 420,550" />

            <!-- Gingiva (Gusi merah muda) -->
            <polygon id="svg-gingiva" class="tooth-zone hitbox" data-id="gingiva" onclick="selectStructure('gingiva')" 
                     points="200,300 450,400 400,550 150,450" />

            <!-- Tulang Alveolar (Tulang rahang bawah) -->
            <polygon id="svg-alveolar" class="tooth-zone hitbox" data-id="alveolar" onclick="selectStructure('alveolar')" 
                     points="150,500 400,600 600,650 900,500 900,750 150,750" />

          </svg>
"""

# Replace between <svg class="tooth-svg"> and </svg>
content = re.sub(r'<svg class="tooth-svg".*?</svg>', new_svg, content, flags=re.DOTALL)

# Since we removed the old leader lines, we should also remove or modify the logic 
# that tried to highlight `.leader-line` to avoid JS errors, but it's safe to leave as querySelectorAll won't fail.

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated SVG to use Image Map Overlay")
