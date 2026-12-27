---
title: "Tóm tắt"
source: content/N15-several-complex-variables/10-stein-manifolds/summary.md
source_hash: "effaab52"
translator: agent
reviewed_by: ""
---

- Một đa tạp Stein lồi chỉnh hình, và các hàm trên đó tách các điểm và cho tọa độ (@def:stei-stein). Các miền chỉnh hình, các đa tạp con đóng của $\mathbb{C}^N$ và các tích là những ví dụ (@prop:stei-examples). Các đa tạp compact có số chiều dương không phải là đa tạp Stein.
- Một đa tạp Stein là hợp của các khối đa diện, và mỗi khối đa diện là một đa tạp con đóng ở gần một hộp (@prop:stei-polyhedra).
- Các bó môđun trên các hàm trơn không có đối đồng điều ở các bậc dương (@lem:stei-fine). Vậy $\bar\partial$ tính được $H^q(X, \Omega^p)$ (@thm:stei-dolbeault). Trên các tập mở giả lồi, $H^q(\Omega, \mathcal{O}) = 0$ với $q \ge 1$ (@cor:stei-vanishing).
- Một ma trận chỉnh hình khả nghịch ở gần $K' \cap K''$ là một tích $c'c''$ (@lem:stei-cartan). Trong chứng minh, ta tách một tổng và lặp lại bước này, và mỗi lần sai số được bình phương.
- Trên một đa tạp Stein, mỗi bó mạch lạc có $H^q = 0$ với $q \ge 1$, và các lát cắt toàn cục của bó sinh ra các thớ (@thm:stei-b). Trước hết, điều này được chứng minh ở gần các hộp (@thm:stei-box).
- Các hàm thác triển được từ các tập giải tích (@cor:stei-extension), và nếu các hàm không có không điểm chung, thì $1$ là một tổ hợp của chúng (@cor:stei-division). Các hệ số tồn tại ở gần các tập compact thích hợp (@cor:stei-compact).
- Các phân thớ đường thẳng được phân loại bởi $H^2(X, \mathbb{Z})$ (@thm:stei-picard). Vậy bài toán Cousin thứ hai chỉ có trở ngại tôpô.
- Ta có $H^q(X, \mathbb{C}) = 0$ với $q > \dim X$ (@cor:stei-topology). Nếu $H^1(X, \mathcal{I}) = 0$ với mọi iđêan mạch lạc, thì $X$ là đa tạp Stein (@thm:stei-serre).
- Phát biểu không kèm chứng minh: @thm:stei-embedding, @thm:stei-grauert, @thm:stei-surfaces và @thm:stei-bundles.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{E}^{p, q}$ | bó các dạng trơn kiểu $(p, q)$ | @sec:stei-manifolds |
| $\Omega^p$ | bó các dạng chỉnh hình bậc $p$ | @sec:stei-manifolds |
| $\hat K_X$ | bao lồi chỉnh hình của một tập compact $K$ trong một đa tạp phức $X$ | @sec:stei-stein |
| $Q$ | hình vuông đóng $\lvert\operatorname{Re}\zeta\rvert \le 1$, $\lvert\operatorname{Im}\zeta\rvert \le 1$ trong $\mathbb{C}$ | @sec:stei-stein |
| $P_\nu$, $K_\nu$ | các khối đa diện mở và các khối đa diện compact, vét cạn một đa tạp Stein | @sec:stei-stein |
| $H^{p, q}(X)$ | đối đồng điều Dolbeault của $X$, tức là các dạng $\bar\partial$-đóng kiểu $(p, q)$ modulo các dạng khớp | @sec:stei-dolbeault |
| $N_r(K)$ | hộp mở quanh một hộp đóng $K$ với các cạnh dài thêm $r$ về cả hai phía | @sec:stei-matrices |
| $H^q(K, \mathcal{F})$ | đối giới hạn của các nhóm $H^q(U, \mathcal{F})$ theo các tập mở $U \supseteq K$ | @sec:stei-box |
| $\lvert s\rvert_\nu$ | độ lớn của một lát cắt $s$ ở gần $K_\nu$, tính theo các hệ số của nó đối với các phần tử sinh cố định | @sec:stei-theorem-b |
| $\mathcal{O}^\ast$ | bó các hàm chỉnh hình không có không điểm | @sec:stei-consequences |
