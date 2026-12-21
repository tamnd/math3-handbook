---
title: Tóm tắt
source: content/G5-algebraic-topology/07-exact-sequences-excision/summary.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

- Một dãy khớp ngắn các phức xích cho một dãy khớp dài trong đồng điều. Đồng cấu nối nâng một chu trình lên, lấy biên của nó rồi kéo ngược về, và dãy này là tự nhiên (@thm:exc-long-exact, @eq:exc-connecting).
- Trong một ánh xạ giữa hai hàng khớp gồm năm nhóm, nếu bốn ánh xạ ngoài là đẳng cấu thì ánh xạ ở giữa cũng vậy (@prop:exc-five-lemma).
- Đồng điều tương đối $H_n(X, A)$ là đồng điều của $C_\bullet(X) / C_\bullet(A)$. Mỗi cặp và mỗi bộ ba có một dãy khớp dài, và $H_n(X, A) = 0$ khi $A \to X$ là một tương đương đồng luân (@def:exc-relative, @prop:exc-pair-sequence).
- Định lý cắt bỏ: nếu bao đóng của $Z$ nằm trong phần trong của $A$ thì $H_n(X \setminus Z, A \setminus Z) \cong H_n(X, A)$. Chứng minh chia các đơn hình theo trọng tâm cho tới khi mỗi mảnh đều nhỏ, và các xích gồm các đơn hình nhỏ có cùng đồng điều với mọi xích (@thm:exc-excision, @def:exc-subdivision, @lem:exc-diameter, @prop:exc-small-chains).
- Với một cặp tốt, $H_n(X, A) \cong \tilde{H}_n(X / A)$. Nhờ nó, đồng điều đơn hình và đồng điều kỳ dị trùng nhau, cho các không gian và cho các cặp (@def:exc-good-pair, @prop:exc-good-pair-quotient, @lem:exc-simplex-pair, @thm:shom-simplicial-singular, @prop:exc-simplicial-singular).
- Phép treo dịch đồng điều rút gọn đi một bậc, và $\tilde{H}_k(S^n)$ bằng $\mathbb{Z}$ khi $k = n$ và bằng $0$ trong các trường hợp khác. Vậy $D^n$ không co rút lên $S^{n-1}$, mỗi ánh xạ $D^n \to D^n$ có một điểm bất động, và các tập mở của $\mathbb{R}^m$ và $\mathbb{R}^n$ không đồng phôi khi $m \ne n$ (@prop:exc-suspension, @thm:exc-spheres, @cor:exc-brouwer, @cor:exc-invariance-dimension).
- Nếu phần trong của $A$ và của $B$ phủ $X$, dãy Mayer-Vietoris trong đồng điều nối $H_n(A \cap B)$, $H_n(A) \oplus H_n(B)$ và $H_n(X)$. Nó cho $H_n(M_g) \cong \mathbb{Z}, \mathbb{Z}^{2g}, \mathbb{Z}$ và $H_n(N_h) \cong \mathbb{Z}, \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2, 0$, đồng điều của các tổng nêm, và đồng điều của $S^1$ cho đường tròn bốn điểm (@thm:exc-mayer-vietoris, @eq:exc-two-cell, @eq:exc-wedge).
- Trên $\mathbb{Q}$, các số Betti của $X = A \cup B$ suy ra từ các số Betti của các mảnh và các hạng $\varphi_n$, và gói Go `mayervietoris` tính chúng (@eq:exc-mv-ranks, @alg:exc-subdivide, @alg:exc-mv).
- Đồng điều địa phương $H_n(M, M - x)$ bằng $\mathbb{Z}$ tại một điểm trong của một đa tạp $n$ chiều và bằng $0$ tại một điểm biên, nên biên được định nghĩa tốt (@def:exc-local-homology, @prop:exc-manifold-local, @cor:exc-boundary).
- Một đĩa được nhúng không tách $S^n$, và một mặt cầu $(n-1)$ chiều được nhúng tách nó thành hai phần, mỗi phần nhận mặt cầu đó làm biên. Một ánh xạ liên tục đơn ánh từ một tập mở của $\mathbb{R}^n$ vào $\mathbb{R}^n$ là ánh xạ mở (@prop:exc-complements, @thm:exc-jordan-brouwer, @thm:exc-invariance-domain).
- Dãy khớp dài là bổ đề con rắn của A6 áp dụng ở từng bậc (Mục 7.7).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\partial_n$ | đồng cấu nối $H_n(C_\bullet) \to H_{n-1}(A_\bullet)$, viết là $\partial$ | @sec:exc-long-exact |
| $C_\bullet(X, A)$ | các xích tương đối $C_\bullet(X) / C_\bullet(A)$ | @sec:exc-long-exact |
| $H_n(X, A)$ | nhóm đồng điều tương đối của cặp $(X, A)$ | @sec:exc-long-exact |
| $\operatorname{Sd}$ | phép chia trọng tâm của các xích, của một đơn hình hoặc của một phức | @sec:exc-excision |
| $C^{\mathcal{U}}_\bullet(X)$, $H^{\mathcal{U}}_n(X)$ | các xích gồm các đơn hình nhỏ đối với phủ $\mathcal{U}$, và đồng điều của chúng | @sec:exc-excision |
| $\Phi$, $\Psi$ | các ánh xạ $x \mapsto (i_* x, -j_* x)$ và $(y, z) \mapsto k_* y + l_* z$ của dãy Mayer-Vietoris | @sec:exc-mayer-vietoris |
| $\varphi_n$ | hạng của $\Phi$ ở bậc $n$, trên $\mathbb{Q}$ | @sec:exc-mayer-vietoris |
| $H_n(X, X - x)$ | nhóm đồng điều địa phương của $X$ tại $x$ | @sec:exc-invariance |
| $\mathbb{H}^n$ | nửa không gian đóng $y_n \ge 0$ của $\mathbb{R}^n$ | @sec:exc-invariance |
