---
title: Tóm tắt
source: content/N3-real-analysis/05-continuous-maps/summary.md
source_hash: "6f1b58cd"
translator: agent
reviewed_by: ""
---

- Một ánh xạ $f \colon X \to Y$ giữa các không gian mêtric là liên tục tại $x$ khi với mỗi $\varepsilon > 0$, một $\delta > 0$ nào đó cho $d(f(x'), f(x)) < \varepsilon$ mỗi khi $d(x', x) < \delta$ (@def:mcont-continuous). Điều này đúng khi và chỉ khi $f$ biến mỗi dãy hội tụ tới $x$ thành một dãy hội tụ tới $f(x)$ (@prop:mcont-sequential), và hợp thành của các ánh xạ liên tục là liên tục (@prop:mcont-composition). Khoảng cách từ một điểm, các tọa độ và phép lấy giá trị tại một điểm của $C[a, b]$ với $d_\infty$ là liên tục. Phép lấy giá trị không liên tục với $d_1$ (@ex:mcont-evaluation).
- Một ánh xạ là liên tục khi và chỉ khi nghịch ảnh của mỗi tập mở là mở, và khi và chỉ khi nghịch ảnh của mỗi tập đóng là đóng (@thm:mcont-open-preimage). Vậy các tập mức của các hàm liên tục là đóng, và tính liên tục chỉ phụ thuộc vào các tập mở (@cor:mcont-equivalent-metrics).
- Một phép đồng phôi là một song ánh liên tục có ánh xạ ngược liên tục (@def:mcont-homeomorphism). Khoảng $(-1, 1)$ đồng phôi với $\mathbb{R}$ (@ex:mcont-line-homeomorphism), và ánh xạ $t \mapsto (\cos t, \sin t)$ từ $[0, 2\pi)$ lên đường tròn là một song ánh liên tục có ánh xạ ngược không liên tục (@ex:mcont-circle-bijection). Các phép đồng phôi giữ sự hội tụ, các tập mở, đóng và trù mật, các điểm cô lập, tính khả li và tính compact (@prop:mcont-topological), và chúng không nhất thiết giữ tính đầy đủ hay tính bị chặn.
- Một ánh xạ liên tục biến các tập compact thành các tập compact (@thm:mcont-compact-image). Vậy một hàm thực liên tục trên một không gian compact khác rỗng có một giá trị lớn nhất và một giá trị nhỏ nhất (@thm:mcont-extreme-value), và một tập compact khác rỗng có một điểm gần nhất với mỗi điểm (@cor:mcont-nearest-point). Một song ánh liên tục từ một không gian compact lên một không gian mêtric là một phép đồng phôi (@thm:mcont-compact-bijection).
- Một ánh xạ là liên tục đều khi với mỗi $\varepsilon$, một $\delta$ dùng được cho mọi điểm (@def:mcont-uniformly-continuous), và mỗi ánh xạ liên tục trên một không gian compact có tính chất này (@thm:mcont-heine-cantor). Các ánh xạ Lipschitz (@def:mcont-lipschitz) và các ánh xạ liên tục Hölder (@def:mcont-holder) là liên tục đều, và $x^\alpha$ là liên tục Hölder với số mũ $\alpha$ trên $[0, \infty)$ (@ex:mcont-powers).
- Môđun liên tục $\omega_f(\delta)$ là độ thay đổi lớn nhất của $f$ trên một bước có độ dài nhiều nhất là $\delta$ (@def:mcont-modulus). Ánh xạ liên tục đều khi và chỉ khi $\omega_f(\delta) \to 0$, và liên tục Hölder khi và chỉ khi $\omega_f(\delta) \le C\delta^\alpha$ (@prop:mcont-modulus). Với $\sqrt{x}$ trên $[0, 1]$, môđun là $\sqrt{\delta}$ (@ex:mcont-sqrt-modulus). Cửa sổ trượt của @alg:mcont-modulus tính môđun của dữ liệu mẫu trong thời gian tuyến tính.
- Với hai tập đóng khác rỗng rời nhau $A$ và $B$, hàm $d(x, A)/(d(x, A) + d(x, B))$ liên tục, bằng $0$ đúng trên $A$ và bằng $1$ đúng trên $B$ (@prop:mcont-urysohn). Vậy mỗi tập đóng là tập không điểm của một hàm liên tục, và các tập đóng rời nhau nằm trong các tập mở rời nhau (@cor:mcont-closed-sets).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\omega_f(\delta)$ | môđun liên tục của $f$, cận trên đúng của $d(f(x), f(y))$ trên các cặp với $d(x, y) \le \delta$ | @sec:mcont-uniform |
