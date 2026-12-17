"""Sinh data/tarot/kho-tarot.js từ các file JSON trong data/tarot/.

Web mở được cả khi chạy trực tiếp từ file (file://), nơi trình duyệt chặn fetch() JSON,
nên kho được nạp bằng thẻ <script>. Sửa nội dung trong các file .json rồi chạy lại:

    python3 data/tarot/tao-kho-js.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GROUPS = ['major-arcana', 'wands', 'cups', 'swords', 'pentacles']
FIELDS = ['tu_khoa', 'y_nghia', 'tinh_yeu', 'gia_dinh', 'cong_viec', 'hoc_tap', 'tai_chinh', 'suc_khoe', 'cam_xuc', 'loi_khuyen']

kb = {}
for g in GROUPS:
    with open(os.path.join(HERE, g + '.json'), encoding='utf-8') as f:
        for c in json.load(f)['cards']:
            kb[c['ten_tieng_anh']] = {
                'vi': c['ten_tieng_viet'],
                'co_khong': c['co_khong']['xuoi'],
                'ket_hop': [{'la': k['la'], 'y': k['y_nghia']} for k in c['ket_hop_voi_la_khac']],
                'xuoi': {k: c['xuoi'][k] for k in FIELDS},
                'nguoc': {k: c['nguoc'][k] for k in FIELDS},
            }
assert len(kb) == 78, len(kb)
out = os.path.join(HERE, 'kho-tarot.js')
with open(out, 'w', encoding='utf-8') as f:
    f.write('/* Tự sinh bởi data/tarot/tao-kho-js.py – đừng sửa tay. Nguồn: các file JSON cùng thư mục. */\n')
    f.write('window.TAROT_KB=')
    json.dump(kb, f, ensure_ascii=False, separators=(',', ':'))
    f.write(';\n')
print('Đã ghi', out, '-', len(kb), 'lá')
