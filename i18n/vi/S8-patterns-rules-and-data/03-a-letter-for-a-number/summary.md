---
title: "Tóm tắt"
source: content/S8-patterns-rules-and-data/03-a-letter-for-a-number/summary.md
source_hash: "ccb35a1b"
translator: agent
reviewed_by: ""
---

- Ở đầu chương, lớp của Kim muốn xếp một hàng 100 hình vuông. Quy tắc của các que là $3n + 1$, và với $n = 100$ nó cho $301$ que.
- Một chữ cái trong một quy tắc thay cho một số, chẳng hạn số thứ tự của bước. Nó không bao giờ là một đồ vật.
- Một quy tắc tổng quát cho số lượng ở một bước bất kỳ từ số thứ tự của bước đó. Một quy tắc bước cho bước tiếp theo từ bước ngay trước nó.
- Để tính giá trị của một quy tắc tại một số, hãy đặt số đó vào chỗ của chữ cái. Nhân trước rồi mới cộng.
- $3n$ là dạng ngắn của $3 \times n$. Với $n = 5$, $3n$ là 15, chứ không phải 35.
- Một dãy bắt đầu từ $a$ và tăng $d$ ở mỗi bước có quy tắc tổng quát $dn + (a - d)$ (@prop:ltr-rule). Hãy kiểm tra một quy tắc với $n = 1$ và $n = 2$.
