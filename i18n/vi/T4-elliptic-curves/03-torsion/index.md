---
title: Điểm xoắn và định lý Nagell-Lutz
source: content/T4-elliptic-curves/03-torsion/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trên $y^2 = x^3 + 1$, điểm $P = (2, 3)$ quay về $O$ sau sáu bước: $6P = O$ (@prop:glaw-e1-z6). Trên $y^2 = x^3 - 2$, điểm $P = (3, 5)$ không bao giờ quay về. Các bội của nó $2P = (129/100, -383/1000)$ và $3P = (164323/29241, -66234835/5000211)$ có tọa độ ngày càng dài (@fig:tors-opening).

::: figure fig:tors-opening {fig=t4-tors-opening width=0.95}
Hai loại điểm hữu tỉ. Bên trái: trên $y^2 = x^3 + 1$, các bội của $P = (2, 3)$ đi qua năm điểm và quay về $O$ tại $6P$. Bên phải: trên $y^2 = x^3 - 2$, các bội của $P = (3, 5)$ đi xa dần, và mẫu số của chúng tăng sau mỗi bước.
:::

Chương này nghiên cứu các điểm có cấp hữu hạn của một đường cong eliptic trên $\mathbb{Q}$. Các công cụ đầu tiên là đại số. Các điểm cấp 2 là các nghiệm của đa thức bậc ba, các điểm cấp 3 là các điểm uốn, và các đa thức chia $\psi_n$ tìm ra các điểm cấp $n$.

Kết quả chính là định lý của Nagell và Lutz. Một điểm có cấp hữu hạn trên $y^2 = x^3 + ax + b$ với $a$ và $b$ nguyên có tọa độ nguyên, và $y$ của nó bằng 0 hoặc là một số có bình phương chia hết $4a^3 + 27b^2$. Điều này để lại một danh sách hữu hạn các ứng viên, và luật nhóm kiểm tra từng ứng viên. Chứng minh dùng định giá $p$-adic của T1 để theo dõi mẫu số của các tọa độ.

Một phương pháp thứ hai rút gọn đường cong modulo một số nguyên tố. Nhóm con xoắn nhúng vào nhóm của đường cong rút gọn, nên cấp của nó chia hết mỗi $\#\tilde{E}(\mathbb{F}_p)$. Chương kết thúc với hai định lý được phát biểu mà không chứng minh: định lý của Siegel rằng một đường cong có hữu hạn điểm nguyên, và định lý của Mazur rằng chỉ có mười lăm nhóm xuất hiện làm nhóm con xoắn trên $\mathbb{Q}$.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các điểm cấp 2 và cấp 3 của một đường cong, và tính các đa thức chia $\psi_n$;
- phát biểu định lý Nagell-Lutz cùng các giả thiết của nó, và dùng nó để tìm nhóm con xoắn của một đường cong;
- chứng minh định lý qua các nhóm con $E(p^k)$ gồm các điểm có $p$ ở mẫu số;
- rút gọn một đường cong modulo một số nguyên tố mà tại đó nó có rút gọn tốt, và chặn nhóm con xoắn bằng cách đếm điểm;
- phát biểu các định lý của Siegel và Mazur, và viết ra một đường cong cho mỗi nhóm trong mười lăm nhóm xoắn.

## Kiến thức cần có

Từ Chương 2 bạn cần luật nhóm (@def:glaw-group, @thm:glaw-group-law), các công thức của nó (@eq:glaw-short-add, @prop:glaw-formulas), biệt thức (@def:glaw-discriminant, @thm:glaw-nonsingular-delta) và các phép đổi biến chấp nhận được (@def:glaw-change). Từ Chương 1 bạn cần các điểm uốn (@def:cubc-flex) và bội giao (@def:cubc-multiplicity). Từ A3 bạn cần [[torsion-subgroup|nhóm con xoắn]] của một nhóm abel (@def:fab-torsion). Từ T1 bạn cần [[p-adic-valuation|định giá $p$-adic]] (@def:cheb-valuation). Từ N5 bạn cần [[complex-torus|xuyến phức]] và đường cong của nó (@prop:ell-torus-curve).
