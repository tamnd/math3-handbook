---
title: Tóm tắt
source: content/G4-manifolds/06-vector-bundles/summary.md
source_hash: "b7f85eaa"
translator: agent
reviewed_by: ""
---

- Mặt trụ $E_0$ và dải Möbius $E_1$ là các phân thớ đường thẳng trên $S^1$. Mặt trụ có một lát cắt không có không điểm, còn mỗi lát cắt của dải đều có một không điểm (@ex:vbd-mobius-section). Phân thớ tiếp xúc $TS^1$ là mặt trụ.
- Một phân thớ vectơ hạng $k$ là một ánh xạ trơn $\pi \colon E \to M$ mà các thớ là không gian vectơ $k$ chiều, và là một tích trên các tập mở nhỏ qua các tầm thường hóa địa phương (@def:vbd-vector-bundle, @def:vbd-trivialization).
- Hai tầm thường hóa sai khác nhau một hàm chuyển nhận giá trị trong $\mathrm{GL}(k, \mathbb{R})$ (@def:vbd-transition). Các hàm chuyển thỏa điều kiện đối chu trình, và mỗi đối chu trình đến từ một phân thớ (@thm:vbd-cocycle). Dải Möbius đến từ đối chu trình $\pm 1$ trên hai cung (@prop:vbd-mobius). Với $TM$, các hàm chuyển là các ma trận Jacobi của các phép đổi bản đồ.
- Một đồng cấu phân thớ là đẳng cấu trên mỗi thớ thì là một đẳng cấu phân thớ (@lem:vbd-fibrewise-iso).
- Một khung địa phương là một họ $k$ lát cắt tạo thành một cơ sở của mỗi thớ (@def:vbd-frame). Một phân thớ là tầm thường khi và chỉ khi nó có một khung toàn cục (@thm:vbd-frame-trivial). Đường tròn, mặt xuyến và $S^3$ là khả song (@prop:vbd-ts3-trivial), còn $S^2$ thì không (@thm:vbd-ts2-nontrivial).
- Tổng Whitney, phân thớ đối ngẫu, tích tensor, phân thớ Hom và phân thớ kéo lùi được dựng theo từng thớ, với các phép toán tương ứng trên các hàm chuyển (@def:vbd-whitney-sum, @def:vbd-pullback). Mỗi phân thớ có một mêtric phân thớ @eq:vbd-bundle-metric. Phân thớ $TS^2 \oplus \varepsilon^1$ là tầm thường, dù $TS^2$ không tầm thường (@prop:vbd-ts2-sum).
- Phân thớ pháp của một đa tạp con của $\mathbb{R}^n$ là một phân thớ con với $TM \oplus NM$ tầm thường (@def:vbd-normal-bundle, @prop:vbd-normal-subbundle). Phân thớ pháp của $S^2$ là tầm thường, và phân thớ pháp của đường tròn lõi của một mặt Möbius là dải Möbius (@ex:vbd-mobius-core).
- Với một đa tạp con compact $M$ của $\mathbb{R}^n$ và $\varepsilon$ nhỏ, ánh xạ $(p, v) \mapsto p + v$ là một vi phôi từ tập các vectơ pháp có độ dài nhỏ hơn $\varepsilon$ lên $\varepsilon$-lân cận của $M$ (@thm:vbd-tubular). Ống bao quanh một đường cong đóng trong $\mathbb{R}^3$ là một xuyến đặc.
- Phân thớ chính tắc $\gamma^1_n$ trên $\mathbb{R}P^n$ có đường thẳng $[\mathbf{x}]$ làm thớ trên $[\mathbf{x}]$ (@def:vbd-tautological). Nó không tầm thường (@prop:vbd-tautological-nontrivial), và $\gamma^1_1$ là dải Möbius (@prop:vbd-tautological-mobius).
- Một phân thớ trên $S^2$ được dán từ hai tích bằng một hàm dán, tức là một vòng các ma trận khả nghịch trên xích đạo (@def:vbd-clutching). Số vòng quấn của cột đầu tiên không đổi khi biến dạng (@lem:vbd-winding-homotopy). Hàm dán của $TS^2$ quay hai vòng (@prop:vbd-clutching-degree), và điều này chứng minh rằng $TS^2$ không tầm thường.
- Mỗi phân thớ đường thẳng trên $S^1$ là mặt trụ hoặc dải Möbius, và ta phân biệt chúng bằng tích các dấu của các hàm chuyển (@thm:vbd-line-bundles-circle).
- Bằng máy tính, điều kiện đối chu trình cho $TS^2$ đúng tới khoảng $10^{-14}$ tại các điểm ngẫu nhiên (@alg:vbd-cocycle), và một tổng các bước góc tìm ra số vòng quấn $2$ của hàm dán của $TS^2$ (@alg:vbd-clutching).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $g_{\alpha\beta}$ | hàm chuyển của hai tầm thường hóa địa phương của một phân thớ vectơ | @sec:vbd-definition |
| $\Gamma(E)$ | không gian vectơ các lát cắt trơn của một phân thớ vectơ $E$ | @sec:vbd-sections |
| $\varepsilon^k$ | phân thớ tầm thường $M \times \mathbb{R}^k$ | @sec:vbd-sections |
| $f^*E$ | phân thớ kéo lùi của một phân thớ vectơ $E$ theo một ánh xạ trơn $f$ | @sec:vbd-constructions |
| $NM$ | phân thớ pháp của một đa tạp con $M$ của $\mathbb{R}^n$ | @sec:vbd-normal |
| $N_pM$ | không gian pháp của $M$ tại $p$, phần bù trực giao của $T_pM$ | @sec:vbd-normal |
| $\gamma^1_n$ | phân thớ đường thẳng chính tắc trên $\mathbb{R}P^n$ | @sec:vbd-tautological |
| $\gamma^k(\mathbb{R}^n)$ | phân thớ chính tắc trên đa tạp Grassmann $\mathrm{Gr}(k, \mathbb{R}^n)$ | @sec:vbd-tautological |
| $E_c$ | phân thớ trên $S^2$ với hàm dán $c$ | @sec:vbd-clutching |
