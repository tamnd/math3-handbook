---
title: Tóm tắt
source: content/G5-algebraic-topology/06-singular-homology/summary.md
source_hash: "2120fded"
translator: agent
reviewed_by: ""
---

- Phép đếm của Euler $V - E + F$ bằng $2$ với một khối đa diện và bằng $0$ với một mặt xuyến. Đồng điều giải thích sự khác biệt này: nó đếm các chu trình không là biên, và mặt xuyến có hai chu trình như vậy ở bậc $1$ (@sec:shom-examples).
- Một phức xích là một dãy các nhóm abel với $\partial \partial = 0$. Đồng điều của nó là các chu trình modulo các biên. Các ánh xạ xích tác động lên đồng điều, và các ánh xạ đồng luân xích với nhau tác động theo cùng một cách (@def:shom-chain-complex, @prop:shom-chain-map-homology, @def:shom-chain-homotopy, @prop:shom-chain-homotopy).
- Với một phức tự do hữu hạn, dạng chuẩn Smith của các ma trận biên cho $H_n \cong \mathbb{Z}^{c_n - r_n - r_{n+1}}$ cộng với các nhóm cyclic ứng với các nhân tử bất biến lớn hơn $1$ (@thm:shom-snf-homology, @alg:shom-snf, @alg:shom-homology).
- Một phức Delta dán các đơn hình dọc theo các mặt của chúng theo một thứ tự. Đồng điều đơn hình của nó đến từ các xích của các đơn hình với biên đan dấu (@def:shom-standard-simplex, @def:shom-simplicial-complex, @def:shom-delta-complex, @prop:shom-dd, @def:shom-simplicial-homology).
- Hai tam giác cho mặt xuyến, $\mathbb{R}P^2$ và chai Klein, với $H_1 \cong \mathbb{Z}^2$, $\mathbb{Z}/2$ và $\mathbb{Z} \oplus \mathbb{Z}/2$, và $H_2 \cong \mathbb{Z}$, $0$ và $0$. Một chương trình tính lại cùng các nhóm đó từ mặt xuyến có $7$ đỉnh và từ bản $6$ đỉnh của $\mathbb{R}P^2$ (@prop:shom-torus, @prop:shom-rp2, @prop:shom-klein, @alg:shom-boundary).
- Đồng điều kỳ dị dùng mọi ánh xạ $\Delta^n \to X$. Nó là một hàm tử, nó tách theo các thành phần liên thông đường, $H_0$ là nhóm tự do trên các thành phần liên thông đường, và một điểm có $H_0 \cong \mathbb{Z}$ và không có đồng điều nào khác (@def:shom-singular, @lem:shom-functor, @lem:shom-components, @thm:shom-h0, @thm:shom-point, @def:shom-reduced).
- Toán tử lăng trụ là một đồng luân xích giữa $f_\sharp$ và $g_\sharp$ với các ánh xạ đồng luân $f$ và $g$. Vậy các không gian tương đương đồng luân có đồng điều đẳng cấu, và các không gian co rút được có đồng điều của một điểm (@prop:shom-prism, @thm:shom-homotopy-invariance, @cor:shom-contractible).
- Một vòng là một chu trình $1$ chiều. Ánh xạ Hurewicz $\pi_1(X, x_0) \to H_1(X)$ là toàn ánh với hạt nhân là nhóm con hoán tử, nên $H_1$ là abel hóa của $\pi_1$. Điều này cho $H_1$ của các mặt cầu, các đồ thị, các mặt, các không gian xạ ảnh và các không gian thấu kính (@lem:shom-paths, @def:shom-hurewicz, @thm:shom-hurewicz, @cor:shom-h1-examples).
- Đồng điều đơn hình và đồng điều kỳ dị trùng nhau với các phức Delta. Các số Betti và các hệ số xoắn là bất biến của không gian, và tổng đan dấu của các số Betti là đặc trưng Euler (@lem:shom-comparison-chain-map, @thm:shom-simplicial-singular, @def:shom-betti, @prop:shom-euler).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\partial_n$ | đồng cấu biên $C_n \to C_{n-1}$ | @sec:shom-chain-complex |
| $Z_n(C)$, $B_n(C)$ | các chu trình và các biên bậc $n$ | @sec:shom-chain-complex |
| $H_n(C)$ | đồng điều $Z_n(C) / B_n(C)$ của một phức xích | @sec:shom-chain-complex |
| $c_n$, $r_n$ | hạng của $C_n$ và hạng của $\partial_n$ | @sec:shom-chain-complex |
| $\Delta^n$ | đơn hình chuẩn $n$ chiều trong $\mathbb{R}^{n+1}$ | @sec:shom-simplicial |
| $\delta_i$ | ánh xạ mặt thứ $i$ $\Delta^{n-1} \to \Delta^n$ | @sec:shom-simplicial |
| $[v_0, \ldots, v_n]$ | đơn hình afin với các đỉnh $v_0, \ldots, v_n$ theo thứ tự này | @sec:shom-simplicial |
| $d_i$ | ánh xạ mặt thứ $i$ của một phức Delta; cũng là nhân tử bất biến thứ $i$ của một ma trận nguyên | @sec:shom-simplicial |
| $\mathcal{K}$ | một phức đơn hình | @sec:shom-simplicial |
| $C^\Delta_n(X)$, $H^\Delta_n(X)$ | các xích đơn hình và đồng điều đơn hình của một phức Delta | @sec:shom-simplicial |
| $C_n(X)$, $H_n(X)$ | các xích kỳ dị và đồng điều kỳ dị của một không gian | @sec:shom-singular |
| $f_\sharp$ | ánh xạ xích trên các xích kỳ dị cảm sinh bởi một ánh xạ $f$ | @sec:shom-singular |
| $\varepsilon$ | ánh xạ tăng cường $C_0(X) \to \mathbb{Z}$ | @sec:shom-singular |
| $\tilde{H}_n(X)$ | đồng điều rút gọn của một không gian | @sec:shom-singular |
| $P$ | toán tử lăng trụ của một đồng luân | @sec:shom-invariance |
| $h$ | đồng cấu Hurewicz $\pi_1(X, x_0) \to H_1(X)$ | @sec:shom-hurewicz |
| $b_n(X)$ | số Betti thứ $n$ của một không gian | @sec:shom-comparison |
| $\chi(X)$ | đặc trưng Euler của một phức Delta hữu hạn | @sec:shom-comparison |
