---
title: "Các mặt cầu"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/07-freu-spheres.md
source_hash: "650283fb"
translator: agent
reviewed_by: ""
---

Bây giờ lấy $X := S^n$. Theo @def:hits-spheres, $S^1$ có điểm gốc $\mathrm{base}$, còn $S^{n+1} \equiv \Sigma S^n$ có điểm gốc $\mathrm{N}$ với $n \ge 1$. Vậy với $n \ge 1$, ánh xạ $\sigma$ của $S^n$ đi tới $\Omega(S^{n+1}, \mathrm{N})$ mà không cần một tương đương nào ở giữa. Mọi mặt cầu đều nằm trong $\mathcal{U}_0$.

::: theorem thm:freu-spheres (Phép treo của các mặt cầu) {lean="none: Lean has no higher inductive types, and the search of 2026-12-29 found no homotopy group of a sphere above degree 1 in Mathlib"}
Cho $n \ge 1$.

1. Với $1 \le k \le 2n - 2$, ánh xạ $\pi_k(\sigma) : \pi_k(S^n) \to \pi_{k+1}(S^{n+1})$ là một đẳng cấu nhóm. Với $k = 2n - 1$, nó là một đồng cấu toàn ánh.
2. Có một đẳng cấu nhóm $\pi_n(S^n) \cong \mathbb{Z}$.

Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_0$ và $\mathcal{U}_1$, và tính ngoại diên của hàm.
:::

::: proof
Phần 1. Theo phần 2 của @cor:trnc-spheres, $S^n$ là $(n - 1)$-liên thông, và $n - 1 \ge 0$. Áp dụng @cor:freu-suspension-groups với $n - 1$ thay cho $n$. Nó cho các đẳng cấu với $1 \le k \le 2(n - 1) = 2n - 2$ và một toàn ánh với $k = 2n - 1$, trong đó $\Sigma S^n \equiv S^{n+1}$.

Phần 2, bằng quy nạp theo $n$. Với $n = 1$, đó là phần 2 của @cor:scir-circle-groups. Với $n = 2$, đó là phần 1 của @cor:hfib-sphere-groups. Cho $n \ge 2$ với $\pi_n(S^n) \cong \mathbb{Z}$. Vì $n \ge 2$, ta có $1 \le n \le 2n - 2$, nên phần 1 với $k := n$ cho $\pi_n(S^n) \cong \pi_{n+1}(S^{n+1})$, và do đó $\pi_{n+1}(S^{n+1}) \cong \mathbb{Z}$.
:::

Bước từ $n = 1$ sang $n = 2$ là chỗ duy nhất mà phần 1 không đủ. Ở đó $2n - 2 = 0$, và phần 1 chỉ cho một toàn ánh $\pi_1(S^1) \to \pi_2(S^2)$. Phân thớ Hopf của Chương 9 lấp chỗ trống này. Từ $n = 2$ trở đi, mỗi bước là định lý Freudenthal với $k = n$, như trong @fig:freu-diagonal.

::: figure fig:freu-diagonal {fig=f11-freu-diagonal width=0.7}
Các bước dọc theo đường chéo từ $\pi_1(S^1)$ tới $\pi_n(S^n)$. Bước đầu tiên là một toàn ánh theo định lý và là một đẳng cấu theo Chương 9. Mỗi bước về sau là một đẳng cấu theo phần 1 của @thm:freu-spheres với $k = n$.
:::

::: example ex:freu-ranges (Các miền với những mặt cầu nhỏ)
Với $2 \le n \le 6$, phần 1 của @thm:freu-spheres cho các miền sau.

| $n$ | $S^n$ liên thông tới bậc | $\sigma$ liên thông tới bậc | đẳng cấu với | toàn ánh với |
| --- | --- | --- | --- | --- |
| $2$ | $1$ | $2$ | $1 \le k \le 2$ | $k = 3$ |
| $3$ | $2$ | $4$ | $1 \le k \le 4$ | $k = 5$ |
| $4$ | $3$ | $6$ | $1 \le k \le 6$ | $k = 7$ |
| $5$ | $4$ | $8$ | $1 \le k \le 8$ | $k = 9$ |
| $6$ | $5$ | $10$ | $1 \le k \le 10$ | $k = 11$ |

Trong @fig:freu-table, miền của hàng $n = 2$ kết thúc tại $k = 2$. Tại $k = 3$, định lý cho toàn ánh $\pi_3(S^2) \to \pi_4(S^3)$, và bảng được trích dẫn cho thấy ở đó là $\mathbb{Z}$ và $\mathbb{Z}/2$. Vậy trong trường hợp này, toàn ánh không phải là một đẳng cấu. @exr:freu-not-injective chứng minh điều này cho các kiểu, với $\pi_4(S^3) \cong \mathbb{Z}/2$ là một kết quả cho trước.
:::

::: example ex:freu-pi3 (Hai con đường tới nhóm thứ ba của mặt cầu 3 chiều)
Con đường thứ nhất: phần 1 của @thm:freu-spheres với $n = k = 2$ cho $\pi_2(S^2) \cong \pi_3(S^3)$, và $\pi_2(S^2) \cong \mathbb{Z}$ theo @cor:hfib-sphere-groups. Đây là bước quy nạp trong chứng minh của phần 2. Con đường thứ hai: đi dọc theo đường chéo từ $\pi_1(S^1)$. Ánh xạ $\pi_1(\sigma) : \pi_1(S^1) \to \pi_2(S^2)$ là một đẳng cấu theo @ex:freu-circle, vốn cũng dùng Chương 9, và $\pi_2(\sigma) : \pi_2(S^2) \to \pi_3(S^3)$ là một đẳng cấu theo phần 1. Con đường thứ hai cho nhiều hơn: hợp thành đưa lớp $\lvert \mathrm{loop} \rvert_0$, vốn sinh ra $\pi_1(S^1)$, tới một phần tử sinh của $\pi_3(S^3)$.
:::

::: corollary cor:freu-dimension (Các mặt cầu có số chiều khác nhau) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so spheres as types have no counterpart there"}

1. Có một đẳng cấu nhóm $\pi_3(S^2) \cong \mathbb{Z}$.
2. Với $n \ge 0$, mặt cầu $S^n$ không phải là $n$-liên thông.
3. Nếu $S^m \simeq S^n$ thì $m = n$.

Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_0$ và $\mathcal{U}_1$, và tính ngoại diên của hàm.
:::

::: proof
Phần 1. Phần 2 của @cor:hfib-sphere-groups cho $\pi_3(S^2) \cong \pi_3(S^3)$, và phần 2 của @thm:freu-spheres cho $\pi_3(S^3) \cong \mathbb{Z}$.

Phần 2. Với $n = 0$, $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ theo @cor:trnc-of-ntype, và $\mathbf{2}$ không co rút được vì $0_{\mathbf{2}} \ne 1_{\mathbf{2}}$. Với $n \ge 1$, nếu $S^n$ là $n$-liên thông thì $\pi_n(S^n)$ sẽ tầm thường theo phần 2 của @prop:scir-vanishing. Nhưng nó đẳng cấu với $\mathbb{Z}$, vốn có hai phần tử khác nhau.

Phần 3. Cho $e : S^m \simeq S^n$. Đẳng thức giữa các số tự nhiên là quyết định được, nên chỉ cần suy ra một mâu thuẫn từ $m \ne n$. Nếu cần thì dùng $e^{-1}$ thay cho $e$, nên ta có thể giả sử $m < n$, và do đó $n \ge 1$. Khi đó $S^n$ là $0$-liên thông theo phần 2 của @cor:trnc-spheres và @lem:trnc-connected-lower. Nếu $m = 0$ thì $\lVert e \rVert_0$ là một tương đương từ $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ tới một kiểu co rút được, theo phần 3 của @lem:trnc-functor, và điều đó sai. Cho $m \ge 1$. Tương đương $e$ không nhất thiết đưa điểm gốc $s_m$ của $S^m$ tới điểm gốc $s_n$ của $S^n$. Nhưng $\lvert e(s_m) \rvert_0 = \lvert s_n \rvert_0$ trong kiểu co rút được $\lVert S^n \rVert_0$, nên tồn tại thuần túy một $w : e(s_m) = s_n$, theo @thm:trnc-paths. Đích cần chứng minh, kiểu rỗng $\mathbf{0}$, là một mệnh đề, nên ta có thể dùng một $w$ như vậy. Khi đó $(e, w)$ là một ánh xạ bảo toàn điểm gốc và là một tương đương, và $\pi_m(e, w) : \pi_m(S^m) \to \pi_m(S^n)$ là một song ánh theo @prop:hfib-connected-map, vì một tương đương là $m$-liên thông. Nguồn của nó đẳng cấu với $\mathbb{Z}$ theo @thm:freu-spheres. Đích của nó tầm thường theo phần 2 của @prop:scir-vanishing, vì $S^n$ là $(n - 1)$-liên thông và $m \le n - 1$. Điều này sai.
:::

Vậy các mặt cầu là các kiểu khác nhau, mỗi số chiều một kiểu, và số chiều của một mặt cầu là một bất biến của kiểu, sai khác một tương đương. Phần 2 hoàn tất nhận xét sau @cor:trnc-spheres: với $n \ge 2$, nhận xét ấy cần đến một nhóm đồng luân.

::: check chk:freu-spheres

1. Vì sao phần 2 của @thm:freu-spheres cần $n \ge 2$ trong bước quy nạp?
2. $\pi_k(S^4) \to \pi_{k+1}(S^5)$ là một đẳng cấu cho tới $k$ nào?
3. Trong phần 3 của @cor:freu-dimension, vì sao ta có thể giả sử rằng $e$ giữ nguyên điểm gốc?
:::
