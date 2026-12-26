---
title: "Tóm tắt"
source: content/T8-diophantine-approximation/08-roth/summary.md
source_hash: "cda79e09"
translator: agent
reviewed_by: ""
---

- Với một số vô tỉ đại số $\alpha$ và $\varepsilon > 0$, chỉ có hữu hạn phân số thỏa mãn $\lvert\alpha - p/q\rvert < q^{-2-\varepsilon}$ (@thm:drot-roth).
- Chỉ số với các trọng số $1/d_1, \dots, 1/d_m$ có tính cộng đối với các tích, và khi lấy đạo hàm, nó giảm không quá trọng số của đạo hàm (@prop:drot-index-rules).
- Tỉ lệ các điểm của hộp có trọng số không quá $m(\frac12 - \varepsilon)$ là không quá $e^{-2\varepsilon^2m}$ (@lem:drot-counting).
- Bổ đề Siegel cho một đa thức nguyên có các hệ số không quá $c^{d_1+\dots+d_m}$ và chỉ số ít nhất $m(\frac12 - \varepsilon)$ tại $(\alpha, \dots, \alpha)$ (@prop:drot-polynomial).
- Tại những phân số tốt với các $q_h^{d_h}$ gần bằng nhau, chỉ số vẫn lớn (@prop:drot-index-at-fractions).
- Các định thức Wronski suy rộng kiểm tra tính độc lập tuyến tính (@lem:drot-wronskian). Nhờ chúng, bổ đề Roth chứng tỏ rằng chỉ số tại các phân số có mẫu số lớn là nhỏ, nếu các bậc giảm nhanh (@thm:drot-roth-lemma).
- Thứ tự các lựa chọn là $\varepsilon$, $m$, $\omega$, các phân số, các bậc. Chứng minh cho một cận về số nghiệm (@thm:drot-davenport-roth), nhưng không cho cận nào về độ lớn của chúng.
- Định lý Ridout hạ số mũ đối với các tử số và mẫu số tạo thành từ các số nguyên tố cho trước (@thm:drot-ridout). Nó cho @cor:drot-lacunary và @cor:drot-mahler. Định lý Lang xử lý các trường số (@thm:drot-lang).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\partial_JP$ | đạo hàm chia của $P$ ứng với đa chỉ số $J$, $\frac1{j_1!\cdots j_m!}\frac{\partial^{j_1+\dots+j_m}P}{\partial x_1^{j_1}\cdots\partial x_m^{j_m}}$ | @sec:drot-index |
| $\operatorname{ind}P$ | chỉ số của một đa thức nhiều biến $P$ tại một điểm, với các trọng số cho trước của các biến | @sec:drot-index |
| $H(x)$ | độ cao tuyệt đối của một phần tử $x$ của một trường số, tức là tích của $\max(1, \lvert x\rvert_v)$ trên mọi chỗ $v$ | @sec:drot-places |
