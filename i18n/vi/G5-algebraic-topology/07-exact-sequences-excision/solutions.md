---
title: "Lời giải"
source: content/G5-algebraic-topology/07-exact-sequences-excision/solutions.md
source_hash: "59e5b0ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exc-examples
1. Tính khớp tại $B$ nói rằng $B$ là đối hạt nhân của $f$, nên $B \cong \mathbb{Z} / m \mathbb{Z}$.
2. Nhóm $\mathbb{Z}$ là tự do, nên dãy chẻ ra, và $\mathbb{Z}^3 \cong A \oplus \mathbb{Z}$. Vậy $A$ là một nhóm con của $\mathbb{Z}^3$, hữu hạn sinh và không xoắn, nên nó tự do theo định lý cấu trúc của nhóm abel hữu hạn sinh. Hạng cộng lại trong một tổng trực tiếp, nên $A$ có hạng $3 - 1 = 2$.
3. Mỗi biên là một chu trình, vì $\partial \partial = 0$. Xích $\partial u$ nằm trong $U$, và nó bằng $-\partial v$, xích này nằm trong $V$. Vậy nó là một chu trình của dải $U \cap V$.
:::

::: answer chk:exc-long-exact
1. Dãy $H_n(A_\bullet) \to H_n(B_\bullet) \to H_n(C_\bullet) \to H_{n-1}(A_\bullet)$ là khớp theo @thm:exc-long-exact, và các nhóm ở hai đầu bằng $0$. Vậy $j_*$ là đơn ánh và toàn ánh.
2. Tập rỗng không có đơn hình kỳ dị nào, nên $C_\bullet(\varnothing) = 0$ và $C_\bullet(X, \varnothing) = C_\bullet(X)$. Vậy $H_n(X, \varnothing) = H_n(X)$.
3. Phần cuối của dãy của cặp là $H_0(A) \to H_0(X) \to H_0(X, A) \to 0$. Nhóm $H_0(X)$ là $\mathbb{Z}$, sinh bởi lớp của một điểm bất kỳ (@thm:shom-h0). Một điểm của $A$ cho một lớp của $H_0(A)$ được gửi tới phần tử sinh này. Vậy $i_*$ là toàn ánh, và $H_0(X, A) = 0$ theo tính khớp.
:::

::: answer chk:exc-excision
1. Có. Phần trong của $A$ trong $S^1$ là nửa đường tròn trên mở, và nó chứa tập đóng $Z$. Cặp sau khi cắt bỏ là $S^1$ bỏ đi cực bắc, một cung mở, với không gian con $A \setminus Z$, gồm hai cung rời nhau ở hai đầu của nó. Cả hai đều là các mảnh của một đường thẳng, và dãy của cặp cho $H_1(S^1, A) \cong \tilde{H}_0(A \setminus Z) \cong \mathbb{Z}$ và $H_n(S^1, A) = 0$ với $n \ne 1$.
2. Một chuỗi các mặt $\sigma_0 \subset \sigma_1 \subset \sigma_2 \subset \sigma_3$ là một thứ tự của $4$ đỉnh, nên có $4! = 24$ đơn hình số chiều $3$.
3. Không. Một cặp tốt $(X, A)$ cần $A$ đóng trong $X$, mà $\mathbb{Q}$ không đóng trong $\mathbb{R}$.
:::

::: answer chk:exc-spheres
1. Không gian $S^1 \times \mathbb{R}^5$ co rút biến dạng lên $S^1 \times \{ 0 \}$, nên nó có đồng điều của $S^1$ (@thm:shom-homotopy-invariance). Vậy $H_0 \cong H_1 \cong \mathbb{Z}$, và $H_k = 0$ với $k \ge 2$.
2. Theo @prop:exc-suspension, $\tilde{H}_{k+1}(S X) \cong \tilde{H}_k(X) = 0$ với mỗi $k \ge 0$. Phép treo liên thông đường, nên $\tilde{H}_0(S X) = 0$ nữa. Mọi nhóm rút gọn của $S X$ đều bằng $0$.
3. Không. Ánh xạ $f(x) = \frac{1}{2} (x + e_1)$ gửi đĩa mở vào chính nó, vì $|f(x)| < \frac{1}{2} (1 + 1) = 1$. Một điểm bất động phải thỏa mãn $x = e_1$, mà điểm này không nằm trong đĩa mở. Định lý Brouwer cần đĩa đóng.
:::

::: answer chk:exc-mayer-vietoris
1. Các cung $U$ và $V$ co rút được, và $U \cap V$ là hai cung rời nhau, nên $\tilde{H}_0(U \cap V) \cong \mathbb{Z}$. Dãy rút gọn chứa $0 \to \tilde{H}_1(S^1) \xrightarrow{\partial} \tilde{H}_0(U \cap V) \to 0$, vì các nhóm của $U$ và $V$ bằng $0$. Vậy $H_1(S^1) \cong \mathbb{Z}$, và các nhóm rút gọn khác bằng $0$.
2. Ở đây $X$ là một đường tròn, với $H_1(X) \cong \mathbb{Z}$ và $H_2(X) = 0$, và $[\varphi] = 2$. Vậy @eq:exc-two-cell là $0 \to H_2(\mathbb{R}P^2) \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to H_1(\mathbb{R}P^2) \to 0$. Phép nhân với $2$ là đơn ánh với đối hạt nhân $\mathbb{Z}/2$. Vậy $H_2(\mathbb{R}P^2) = 0$ và $H_1(\mathbb{R}P^2) \cong \mathbb{Z}/2$.
3. Một điểm của một mặt cầu có một đĩa đóng làm lân cận, nên @eq:exc-wedge áp dụng được. Nó cho $\tilde{H}_n(S^1 \vee S^2) \cong \tilde{H}_n(S^1) \oplus \tilde{H}_n(S^2)$. Vậy $H_0 \cong H_1 \cong H_2 \cong \mathbb{Z}$, và $H_n = 0$ với $n \ge 3$.
:::

::: answer chk:exc-invariance
1. Mỗi điểm của $\mathbb{R}$ có lân cận $\mathbb{R}$, nên theo ý 1 của @prop:exc-manifold-local, nhóm này là $\mathbb{Z}$ ở bậc $1$ và $0$ ở các bậc khác. Nửa đường thẳng là $\mathbb{H}^1$, và $0$ nằm trên biên của nó, nên mọi nhóm địa phương của nó tại $0$ đều bằng $0$ theo ý 2. Trực tiếp hơn: $[0, \infty)$ và $(0, \infty)$ đều co rút được.
2. Theo ý 2 của @prop:exc-complements với $n = 4$ và $k = 1$, nhóm rút gọn khác không duy nhất là $\tilde{H}_2 \cong \mathbb{Z}$. Vậy $H_0 \cong H_2 \cong \mathbb{Z}$, và các nhóm khác bằng $0$.
3. Không. Theo @thm:exc-invariance-domain, ảnh phải mở trong $\mathbb{R}^2$. Điểm $0$ của $\mathbb{H}^2$ có các điểm $(0, -t)$ với $t > 0$ ở gần nó, nằm ngoài $\mathbb{H}^2$, nên $\mathbb{H}^2$ không mở.
:::

## Bài tập

::: solution exr:exc-disc-pair
Không gian $S^{n-1}$ khác rỗng khi $n \ge 1$, nên dãy rút gọn của cặp áp dụng được:
$$ \tilde{H}_k(D^n) \to H_k(D^n, S^{n-1}) \xrightarrow{\partial} \tilde{H}_{k-1}(S^{n-1}) \to \tilde{H}_{k-1}(D^n) . $$
Đĩa co rút được, nên các nhóm ở hai đầu bằng $0$ và $\partial$ là một đẳng cấu. Theo @thm:exc-spheres, $H_k(D^n, S^{n-1})$ bằng $\mathbb{Z}$ khi $k = n$ và bằng $0$ khi $k \ne n$.

Cặp $(D^n, S^{n-1})$ là một cặp tốt, và $D^n / S^{n-1} \cong S^n$. Vậy @prop:exc-good-pair-quotient cho $H_k(D^n, S^{n-1}) \cong \tilde{H}_k(S^n)$, cùng một đáp số.
:::

::: solution exr:exc-wedge-mv
Thu cung mở của đường tròn thứ hai về $x_0$. Việc này co rút biến dạng $U$ về đường tròn thứ nhất, nên $U$ có kiểu đồng luân của $S^1$, và $V$ cũng vậy. Phần giao $U \cap V$ là hợp của hai cung mở, một hình chữ thập có tâm $x_0$. Nó co rút biến dạng lên $x_0$, nên nó co rút được.

Phần trong của $U$ và của $V$ phủ $X$, và $U \cap V$ khác rỗng. Trong dãy rút gọn, các nhóm của $U \cap V$ bằng $0$, nên
$$ \Psi \colon \tilde{H}_n(U) \oplus \tilde{H}_n(V) \to \tilde{H}_n(X) $$
là một đẳng cấu. Vậy $H_1(X) \cong \mathbb{Z}^2$, $H_0(X) \cong \mathbb{Z}$, và $H_n(X) = 0$ với $n \ge 2$. Điều này khớp với @eq:exc-wedge, và $\Psi$ là ánh xạ cảm sinh bởi hai phép nhúng ở đó.
:::

::: solution exr:exc-euler-sphere
Với $n \ge 1$, $b_0(S^n) = b_n(S^n) = 1$, và các số Betti khác bằng $0$. Vậy $\chi(S^n) = 1 + (-1)^n$. Với $n = 0$, tổng là $b_0 = 2$, cũng đúng công thức đó.

Biên của đơn hình $(n + 1)$ chiều có $n + 2$ đỉnh, và mỗi tập gồm $k + 1$ đỉnh trong số đó căng một đơn hình $k$ chiều, với $0 \le k \le n$. Vậy tổng đan dấu của các số đếm là
$$ \sum_{k=0}^{n} (-1)^k \binom{n + 2}{k + 1} = - \sum_{j=1}^{n+1} (-1)^j \binom{n + 2}{j} = 1 + (-1)^{n+2} = 1 + (-1)^n , $$
vì tổng theo mọi $j$ từ $0$ tới $n + 2$ bằng $(1 - 1)^{n+2} = 0$.
:::

::: solution exr:exc-pair-point
Dãy của cặp là
$$ 0 \to H_1(S^1) \to H_1(S^1, A) \xrightarrow{\partial} H_0(A) \xrightarrow{i_*} H_0(S^1) \to H_0(S^1, A) \to 0 , $$
vì $H_1(A) = 0$. Ở đây $H_0(A) \cong \mathbb{Z}^2$, một phần tử sinh cho mỗi điểm, và $i_*(a, b) = a + b$. Ánh xạ này là toàn ánh, nên $H_0(S^1, A) = 0$. Hạt nhân của nó sinh bởi $(1, -1)$. Vậy $0 \to \mathbb{Z} \to H_1(S^1, A) \to \mathbb{Z} \to 0$ là khớp. Dãy chẻ ra vì $\mathbb{Z}$ tự do, và $H_1(S^1, A) \cong \mathbb{Z}^2$. Với $n \ge 2$, các nhóm $H_n(S^1)$ và $H_{n-1}(A)$ bằng $0$, nên $H_n(S^1, A) = 0$.

Cặp này là tốt: $A$ là một co rút biến dạng của hai cung đóng nhỏ quanh các điểm của nó. Thương $S^1 / A$ là một đường tròn với hai điểm được nhập làm một, tức là tổng nêm $S^1 \vee S^1$. Theo @prop:exc-good-pair-quotient và @eq:exc-wedge, $H_1(S^1, A) \cong \tilde{H}_1(S^1 \vee S^1) \cong \mathbb{Z}^2$, như trước.
:::

::: solution exr:exc-lean-exact
Mở định nghĩa ra. Với mỗi `y`, ta chứng minh cả hai chiều. Phép rút gọn của `y` bằng `0` khi và chỉ khi `2` chia hết `y`, và khi đó `y = 2 * k`.

```lean
import Mathlib.Algebra.Exact.Basic
import Mathlib.Data.ZMod.Basic

example : Function.Exact (fun n : ℤ => 2 * n) (fun n : ℤ => (n : ZMod 2)) := by
  intro y
  constructor
  · intro h
    obtain ⟨k, hk⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd y 2).mp h
    exact ⟨k, hk.symm⟩
  · rintro ⟨k, rfl⟩
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).mpr ⟨k, rfl⟩
```

Ánh xạ thứ nhất là đơn ánh, và ánh xạ thứ hai là toàn ánh. Vậy dãy $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ là khớp ngắn, và nó không chẻ ra, vì $\mathbb{Z}$ không có phần tử cấp $2$.
:::

::: solution exr:exc-punctured-space
Quy nạp theo $k$. Với $k = 1$, $X$ có kiểu đồng luân của $S^{n-1}$ (@prop:htpy-punctured-space), và @thm:exc-spheres cho các nhóm.

Cho $k \ge 2$. Xoay không gian để các điểm $p_1, \dots, p_k$ có tọa độ thứ nhất khác nhau, với $p_k$ lớn nhất. Chọn $c$ và $\delta > 0$ sao cho tấm $c - \delta < x_1 < c + \delta$ không chứa điểm $p_i$ nào, và chỉ $p_k$ có $x_1 > c$. Đặt
$$ A = \{ x_1 > c - \delta \} \setminus \{ p_k \} , \qquad B = \{ x_1 < c + \delta \} \setminus \{ p_1, \dots, p_{k-1} \} . $$
Đây là các tập mở phủ $X$. Một nửa không gian mở đồng phôi với $\mathbb{R}^n$, nên $A$ là $\mathbb{R}^n$ bỏ đi một điểm và $B$ là $\mathbb{R}^n$ bỏ đi $k - 1$ điểm. Phần giao là tấm mở, nó lồi và khác rỗng. Các nhóm rút gọn của nó bằng $0$, nên dãy rút gọn cho $\tilde{H}_i(X) \cong \tilde{H}_i(A) \oplus \tilde{H}_i(B)$. Theo giả thiết quy nạp, nhóm này là $\mathbb{Z} \oplus \mathbb{Z}^{k-1}$ khi $i = n - 1$ và là $0$ trong các trường hợp khác.

Với $n = 1$, cùng lập luận vẫn chạy, và kết quả vẫn đúng: $\tilde{H}_0(X) \cong \mathbb{Z}^k$. Nhưng giờ nhóm này nằm ở bậc $0$, nên nó đếm các thành phần liên thông đường. Đường thẳng bỏ đi $k$ điểm là $k + 1$ khoảng mở.
:::

::: solution exr:exc-knot-complement
Theo ý 2 của @prop:exc-complements với $n = 3$ và $k = 1$, $H_0(S^3 \setminus C) \cong H_1(S^3 \setminus C) \cong \mathbb{Z}$, và các nhóm khác bằng $0$. Điều này đúng với mỗi đường tròn được nhúng.

Lấy $S^3 = \{ (z, w) \in \mathbb{C}^2 : |z|^2 + |w|^2 = 1 \}$ và nút tầm thường $\{ w = 0 \}$. Phần bù của nó là tập $w \ne 0$. Đồng luân $((z, w), t) \mapsto ((1 - t) z, w) / |((1 - t) z, w)|$ nằm trong tập này và co rút biến dạng nó về đường tròn $z = 0$. Vậy nhóm của nút tầm thường là $\mathbb{Z}$.

Theo @prop:svk-trefoil, nhóm của nút ba lá là $G = \langle x, y \mid x^2 = y^3 \rangle$. Nó toàn cấu lên $\mathbb{Z}/2 \ast \mathbb{Z}/3$, với $x$ và $y$ được gửi tới các phần tử sinh. Trong tích tự do đó, $x y$ và $y x$ là các từ rút gọn khác nhau, nên $G$ không abel và không đẳng cấu với $\mathbb{Z}$. Abel hóa của $G$ là $\mathbb{Z}^2 / \langle (2, -3) \rangle$. Vectơ $(2, -3)$ là một phần của cơ sở $(2, -3), (1, -1)$ của $\mathbb{Z}^2$, vì định thức bằng $1$. Vậy thương là $\mathbb{Z}$, như @thm:shom-hurewicz đòi hỏi.
:::

::: solution exr:exc-four-lemma
1. Đây là nửa sau của chứng minh @prop:exc-five-lemma. Cho $z \in B_3$. Vì $f_4$ là toàn ánh nên $\beta_3 z = f_4(y)$. Khi đó $f_5(\alpha_4 y) = \beta_4 \beta_3 z = 0$, nên $\alpha_4 y = 0$ vì $f_5$ là đơn ánh, và $y = \alpha_3 x$. Giờ $\beta_3 (z - f_3 x) = 0$, nên $z - f_3 x = \beta_2 f_2(v)$ vì $f_2$ là toàn ánh. Vậy $z = f_3(x + \alpha_2 v)$.
2. Đây là nửa đầu. Cho $f_3(x) = 0$. Khi đó $f_4(\alpha_3 x) = 0$, nên $\alpha_3 x = 0$ vì $f_4$ là đơn ánh, và $x = \alpha_2 y$. Giờ $\beta_2 f_2(y) = 0$, nên $f_2(y) = \beta_1 f_1(w)$ vì $f_1$ là toàn ánh. Khi đó $f_2(y - \alpha_1 w) = 0$, nên $y = \alpha_1 w$ vì $f_2$ là đơn ánh, và $x = \alpha_2 \alpha_1 w = 0$.
3. Bổ đề năm cần một đồng cấu $f_3$ giữa các hạng tử ở giữa, với mọi hình vuông giao hoán. Một đẳng cấu trừu tượng giữa các hạng tử ở hai đầu không cho ánh xạ nào như vậy. Thật ra ở đây không có $f_3$ nào như vậy: với $0$ ở hai đầu của mỗi hàng, nó sẽ là một đẳng cấu theo bổ đề, nhưng $\mathbb{Z}$ không đẳng cấu với $\mathbb{Z} \oplus \mathbb{Z}/2$.
:::

::: solution exr:exc-disc-local
Cho $|x| < 1$. Quả cầu mở $\{ |y| < 1 \}$ là một lân cận của $x$ đồng phôi với $\mathbb{R}^n$. Vậy theo ý 1 của @prop:exc-manifold-local, $H_k(D^n, D^n - x)$ bằng $\mathbb{Z}$ khi $k = n$ và bằng $0$ trong các trường hợp khác.

Cho $|x| = 1$. Đĩa co rút được. Tập $D^n - x$ có hình sao đối với $0$: với $y \ne x$ trong $D^n$ và $0 \le t < 1$, $|t y| < 1$, nên đoạn thẳng từ $y$ tới $0$ không đi qua $x$. Vậy $D^n - x$ cũng co rút được, và dãy rút gọn của $(D^n, D^n - x)$ cho $H_k(D^n, D^n - x) = 0$ với mọi $k$.

Một phép đồng phôi $h$ của $D^n$ bảo toàn đồng điều địa phương. Vậy nó gửi các điểm của $S^{n-1}$ vào $S^{n-1}$, và $h^{-1}$ cũng vậy, nên $h(S^{n-1}) = S^{n-1}$. Mỗi điểm của $\mathbb{R}^n$ có nhóm $\mathbb{Z}$ ở bậc $n$, còn các điểm của $S^{n-1}$ trong $D^n$ thì không. Vậy $D^n$ không đồng phôi với $\mathbb{R}^n$. (Tính compact cũng cho thấy điều này.)
:::

::: solution exr:exc-rp2-mv
Dải Möbius $U$ và hình vành khăn $U \cap V$ có kiểu đồng luân của các đường tròn lõi của chúng. Đường tròn lõi của hình vành khăn song song với đường tròn biên của dải, nên nó chạy hai lần quanh lõi của $U$ (@ex:exc-mv-klein). Đĩa $V$ co rút được. Dãy rút gọn là
$$ 0 \to H_2(\mathbb{R}P^2) \to H_1(U \cap V) \xrightarrow{\Phi} H_1(U) \oplus H_1(V) \xrightarrow{\Psi} H_1(\mathbb{R}P^2) \to \tilde{H}_0(U \cap V) = 0 , $$
với $H_2(U) = H_2(V) = 0$. Trong các cơ sở cho bởi các lõi, $\Phi(1) = (2, 0)$ trong $\mathbb{Z} \oplus 0$. Ánh xạ này là đơn ánh với đối hạt nhân $\mathbb{Z}/2$. Vậy $H_2(\mathbb{R}P^2) = 0$ và $H_1(\mathbb{R}P^2) \cong \mathbb{Z}/2$. Với $n \ge 3$, mọi nhóm trong dãy đều bằng $0$. Đây là kết quả của @eq:exc-two-cell với $[\varphi] = 2$.
:::

::: solution exr:exc-subdivide-compute
Với các mặt cực đại `k` của một phức, vòng lặp `k = Subdivide(k)` theo sau bởi `c := New(k)`, `c.Counts()`, `Betti(c)` và `c.Euler()` cho bảng dưới đây. Mặt xuyến có các tam giác $\{ i, i + 1, i + 3 \}$ và $\{ i, i + 2, i + 3 \}$ mod $7$. Mặt phẳng xạ ảnh có $10$ tam giác của nửa khối hai mươi mặt.

| phức | mức 0 | mức 1 | mức 2 | các số Betti | $\chi$ |
| --- | --- | --- | --- | --- | --- |
| biên của một tứ diện | $4, 6, 4$ | $14, 36, 24$ | $74, 216, 144$ | $1, 0, 1$ | $2$ |
| mặt xuyến | $7, 21, 14$ | $42, 126, 84$ | $252, 756, 504$ | $1, 2, 1$ | $0$ |
| mặt phẳng xạ ảnh | $6, 15, 10$ | $31, 90, 60$ | $181, 540, 360$ | $1, 0, 0$ | $1$ |

Mỗi mức suy ra từ mức trước nó qua các số đếm $f_0 + f_1 + f_2$, $2 f_1 + 6 f_2$ và $6 f_2$ của @alg:exc-subdivide. Các số Betti như nhau ở mọi mức. Phép chia có cùng không gian, và đồng điều đơn hình là đồng điều kỳ dị (@thm:shom-simplicial-singular). Đặc trưng Euler không thay đổi: $\chi(\operatorname{Sd} \mathcal{K}) = (f_0 + f_1 + f_2) - (2 f_1 + 6 f_2) + 6 f_2 = f_0 - f_1 + f_2$.
:::

::: solution exr:exc-mv-compute
Gọi đỉnh đó là $0$. Sao $A$ của nó gồm $5$ tam giác quanh $0$, một đĩa. $5$ tam giác còn lại tạo thành $B$, một dải Möbius, và $A \cap B$ là liên kết của đỉnh $0$, một chu trình gồm $5$ cạnh. `Sequence` trả về các hàng dưới đây.

| $n$ | $b_n(A \cap B)$ | $b_n(A)$ | $b_n(B)$ | $\varphi_n$ | $b_n(X)$ theo @eq:exc-mv-ranks |
| --- | --- | --- | --- | --- | --- |
| $0$ | $1$ | $1$ | $1$ | $1$ | $1 + 1 - 1 = 1$ |
| $1$ | $1$ | $0$ | $1$ | $1$ | $0 + 1 - 1 + 1 - 1 = 0$ |
| $2$ | $0$ | $0$ | $0$ | $0$ | $0 + 0 - 0 + 1 - 1 = 0$ |

Các dự đoán khớp với các số Betti $1, 0, 0$ của $X$. Liên kết chạy hai lần quanh lõi của dải, nên $\varphi_1 = 1$: trên $\mathbb{Q}$, ánh xạ $1 \mapsto 2$ là một đẳng cấu. Trên $\mathbb{Z}$, đối hạt nhân của nó là $\mathbb{Z}/2$, tức là $H_1(\mathbb{R}P^2)$. Trên $\mathbb{Q}$, đối hạt nhân là $\mathbb{Q} / 2 \mathbb{Q} = 0$. Một số Betti chỉ đếm phần tự do của một nhóm, và phần xoắn biến mất trên $\mathbb{Q}$.
:::

::: solution exr:exc-natural
Với một ánh xạ xích $f$, $f_* [z] = [f z]$. Vậy $(g f)_* = g_* f_*$, và $\beta i = i' \alpha$ cho $\beta_* i_* = i'_* \alpha_*$. Tương tự, $\gamma j = j' \beta$ cho $\gamma_* j_* = j'_* \beta_*$.

Cho $c$ là một chu trình của $C_n$, và chọn $b$ và $a$ như trong @eq:exc-connecting, để $j(b) = c$, $i(a) = \partial b$ và $\partial [c] = [a]$. Khi đó $\gamma(c)$ là một chu trình của $C'_n$. Phần tử $\beta(b)$ thỏa mãn $j' \beta(b) = \gamma j(b) = \gamma(c)$. Ngoài ra
$$ \partial \beta(b) = \beta(\partial b) = \beta i(a) = i' \alpha(a) . $$
Vậy $\beta(b)$ và $\alpha(a)$ là một bộ lựa chọn cho phép dựng @eq:exc-connecting ở hàng thứ hai, áp dụng cho $\gamma(c)$. Mục 7.2 đã chứng minh rằng lớp không phụ thuộc vào các lựa chọn. Vậy $\partial' [\gamma(c)] = [\alpha(a)]$, tức là $\partial' \gamma_* [c] = \alpha_* \partial [c]$.
:::

::: solution exr:exc-mv-from-excision
Viết hai dãy của các cặp thành hai hàng, với các ánh xạ cảm sinh bởi các phép nhúng:
$$ \begin{array}{ccccccc} H_n(A \cap B) & \xrightarrow{a} & H_n(B) & \xrightarrow{b} & H_n(B, A \cap B) & \xrightarrow{c} & H_{n-1}(A \cap B) \\ \downarrow f & & \downarrow g & & \downarrow h & & \downarrow f \\ H_n(A) & \xrightarrow{a'} & H_n(X) & \xrightarrow{b'} & H_n(X, A) & \xrightarrow{c'} & H_{n-1}(A) \end{array} $$
Các hình vuông giao hoán theo ý 4 của @prop:exc-pair-sequence. Ánh xạ $h$ là một đẳng cấu theo @thm:exc-excision. Ở đây $f = i_*$, $a = j_*$, $a' = k_*$ và $g = l_*$. Định nghĩa
$$ \Phi(x) = (f x, -a x) , \qquad \Psi(y, z) = a' y + g z , \qquad \Delta = c h^{-1} b' \colon H_n(X) \to H_{n-1}(A \cap B) . $$
Ở đây $\Phi$ và $\Psi$ là các ánh xạ của @thm:exc-mayer-vietoris, và $\Delta = -\partial$. Dấu không ảnh hưởng tới tính khớp. Ta kiểm tra tính khớp tại ba vị trí. Mỗi bước dùng một hình vuông và các hàng khớp.

Tại $H_n(A) \oplus H_n(B)$: $\Psi \Phi(x) = a' f x - g a x = 0$. Ngược lại, cho $a' y + g z = 0$. Khi đó $h b z = b' g z = -b' a' y = 0$, nên $b z = 0$ và $z = a x_0$ với một $x_0$ nào đó. Giờ $a'(y + f x_0) = a' y + g a x_0 = 0$, nên $y + f x_0 = c' e'$ với một $e'$ nào đó. Viết $e' = h e$. Khi đó $c' h e = f c e$, nên $y = f(c e - x_0)$. Với $x = c e - x_0$ ta được $\Phi(x) = (y, a x_0) = (y, z)$, vì $a c = 0$.

Tại $H_n(X)$: $\Delta(a' y) = c h^{-1} b' a' y = 0$, và $\Delta(g z) = c h^{-1} h b z = c b z = 0$. Ngược lại, cho $\Delta w = 0$. Khi đó $h^{-1} b' w = b z$ với một $z$ nào đó, nên $b'(w - g z) = b' w - h b z = 0$. Vậy $w - g z = a' y$ với một $y$ nào đó, và $w = \Psi(y, z)$.

Tại $H_{n-1}(A \cap B)$: đặt $e = h^{-1} b' w$. Khi đó $a \Delta w = a c e = 0$ và $f \Delta w = f c e = c' h e = c' b' w = 0$, nên $\Phi \Delta = 0$. Ngược lại, cho $\Phi(x) = 0$, tức là $f x = 0$ và $a x = 0$. Khi đó $x = c e$ với một $e$ nào đó. Vì $c' h e = f c e = 0$ nên $h e = b' w$ với một $w$ nào đó, và $\Delta w = c e = x$.
:::

::: solution exr:exc-brouwer-variant
1. Cho $D$ là một quả cầu đóng chứa $Y$, và cho $r \colon D \to Y$ gửi $x$ tới điểm của $Y$ gần $x$ nhất. Điểm này tồn tại vì $Y$ compact, và duy nhất vì $Y$ lồi. Nó là điểm $r(x) \in Y$ với $(x - r(x)) \cdot (q - r(x)) \le 0$ với mọi $q \in Y$. Đặt $q = r(y)$ vào bất đẳng thức này, và $q = r(x)$ vào bất đẳng thức cho $y$, rồi cộng lại. Ta được $|r(x) - r(y)|^2 \le (x - y) \cdot (r(x) - r(y))$, nên $|r(x) - r(y)| \le |x - y|$, và $r$ liên tục. Với một ánh xạ $f \colon Y \to Y$, ánh xạ $f r \colon D \to D$ có một điểm bất động $x$ theo @cor:exc-brouwer, vì $D$ đồng phôi với $D^n$. Khi đó $x = f(r(x))$ nằm trong $Y$, nên $r(x) = x$ và $f(x) = x$. Giả thiết có điểm trong là không cần thiết.
2. Giả sử $g(x) \ne 0$ với mọi $x$. Khi đó $x \mapsto g(x) / |g(x)|$ là một ánh xạ $D^n \to S^{n-1}$, và nó giữ cố định mỗi điểm của $S^{n-1}$. Đây là một phép co rút, điều mà ý 1 của @cor:exc-brouwer loại trừ.
3. Lại giả sử $g$ không có không điểm. Với $x \in S^{n-1}$ và $t \in [0, 1]$, đặt $H(x, t) = (1 - t) x + t g(x)$. Khi đó $H(x, t) \cdot x = (1 - t) + t \, g(x) \cdot x > 0$, nên $H(x, t) \ne 0$. Định nghĩa $F \colon D^n \to \mathbb{R}^n \setminus \{ 0 \}$ bởi $F(y) = g(2 y)$ khi $|y| \le \frac{1}{2}$, và bởi $F(y) = H(y / |y|, 2 - 2 |y|)$ khi $\frac{1}{2} \le |y| \le 1$. Hai công thức trùng nhau khi $|y| = \frac{1}{2}$, nên $F$ liên tục theo bổ đề dán. Khi $|y| = 1$, $F(y) = y$. Vậy $F / |F|$ là một phép co rút từ $D^n$ lên $S^{n-1}$, điều này không thể xảy ra.
:::

::: solution exr:exc-boundary-maps
1. Cho $x$ là một điểm trong, với một bản đồ $h \colon U \to h(U) \subseteq \mathbb{H}^n$ và $h(x)_n > 0$. Các điểm của tập mở $h^{-1}(\{ y_n > 0 \})$ là các điểm trong, nên tập các điểm trong là mở. Theo @cor:exc-boundary, $\partial M$ là phần bù của nó, nên $\partial M$ đóng. Giờ cho $x \in \partial M$, với một bản đồ $h$ sao cho $h(x)$ nằm trên siêu phẳng. Lại theo @cor:exc-boundary, một điểm của $U$ là điểm biên khi và chỉ khi $h$ gửi nó lên siêu phẳng. Vậy thu hẹp của $h$ là một phép đồng phôi từ $U \cap \partial M$ lên một tập con mở của siêu phẳng $\mathbb{R}^{n-1}$. Cùng với tính Hausdorff của $M$, điều này cho thấy $\partial M$ là một đa tạp $(n - 1)$ chiều. Mỗi điểm của nó có một lân cận đồng phôi với một tập con mở của $\mathbb{R}^{n-1}$, và do đó đồng phôi với $\mathbb{R}^{n-1}$. Theo @prop:exc-manifold-local, nó không có điểm biên.
2. Theo @cor:exc-boundary, $f(\partial M) \subseteq \partial N$, và $f^{-1}(\partial N) \subseteq \partial M$. Vậy $f$ biến $\partial M$ lên $\partial N$. Thu hẹp của một phép đồng phôi lên một không gian con là một phép đồng phôi lên ảnh của nó.
3. Trong hình vành khăn, các điểm có tọa độ thứ hai bằng $0$ hoặc $1$ có các bản đồ nửa mặt phẳng gửi chúng lên đường thẳng biên, và các điểm còn lại có các đĩa quanh chúng. Vậy biên của nó là $S^1 \times \{ 0, 1 \}$, hai đường tròn, và không liên thông. Viết dải Möbius là $[0, 1] \times [-1, 1]$ với $(0, y)$ được dán với $(1, -y)$. Tương tự, biên của nó là ảnh của các cạnh $y = 1$ và $y = -1$. Phép dán nối đầu cuối $(1, 1)$ của cạnh thứ nhất với đầu đầu $(0, -1)$ của cạnh thứ hai, và nối $(1, -1)$ với $(0, 1)$. Vậy biên là một đường tròn, và liên thông. Theo ý 2, một phép đồng phôi sẽ biến biên này lên biên kia, nên hai không gian không đồng phôi.
:::

::: solution exr:exc-brouwer-domain
1. Cho $V \subseteq M$ mở và $x \in V$. Chọn một bản đồ $\psi$ của $N$ quanh $f(x)$, một phép đồng phôi từ một tập mở $W$ lên một tập con mở của $\mathbb{R}^n$. Rồi chọn một bản đồ $\phi$ của $M$ quanh $x$ có miền xác định $U$ nằm trong $V \cap f^{-1}(W)$. Ánh xạ $\psi f \phi^{-1} \colon \phi(U) \to \mathbb{R}^n$ liên tục và đơn ánh, nên ảnh của nó mở theo @thm:exc-invariance-domain. Vậy $f(U) = \psi^{-1}(\psi f \phi^{-1}(\phi(U)))$ mở trong $W$, do đó mở trong $N$. Nó chứa $f(x)$ và nằm trong $f(V)$. Vậy $f(V)$ mở, và $f$ là ánh xạ mở. Một ánh xạ mở, liên tục và đơn ánh là một phép đồng phôi lên ảnh của nó.
2. Ảnh $f(M)$ compact, do đó đóng trong không gian Hausdorff $N$. Nó mở theo ý 1, và khác rỗng. Vì $N$ liên thông nên $f(M) = N$.
3. Giả sử $f \colon S^n \to \mathbb{R}^n$ liên tục và đơn ánh. Mặt cầu là một đa tạp $n$ chiều compact và $\mathbb{R}^n$ liên thông, nên $f$ là toàn ánh theo ý 2. Nhưng $\mathbb{R}^n$ không compact, trong khi ảnh của một không gian compact là compact. Giờ cho $f \colon M \to N$ liên tục và đơn ánh, với $M$ là một đa tạp $n$ chiều khác rỗng và $N$ là một đa tạp $m$ chiều, $m < n$. Ánh xạ $x \mapsto (f(x), 0)$ vào đa tạp $n$ chiều $N \times \mathbb{R}^{n-m}$ liên tục và đơn ánh. Ảnh của nó mở theo ý 1, nhưng nó nằm trong $N \times \{ 0 \}$, tập này không chứa tập mở khác rỗng nào.
:::

::: solution exr:exc-eilenberg-steenrod
Viết $\tilde{h}_n(X)$ cho hạt nhân của ánh xạ $h_n(X) \to h_n(\text{point})$. Nếu $X$ co rút được, tiên đề đồng luân cho thấy $h_n(X) \to h_n(\text{point})$ là một đẳng cấu.

1. *Hai điểm.* Cho $X = \{ p, q \}$ và $A = \{ p \}$. Cắt bỏ $\{ p \}$, tập vừa mở vừa đóng, cho $h_n(X, A) \cong h_n(\{ q \})$. Ánh xạ hằng $X \to A$ là một nghịch đảo trái của phép nhúng, nên $h_n(A) \to h_n(X)$ là đơn ánh và chẻ ra với mỗi $n$. Khi đó mỗi $\partial$ bằng $0$, và $h_n(X) \cong h_n(A) \oplus h_n(X, A)$. Vậy $h_0(S^0) \cong G^2$, $\tilde{h}_0(S^0) \cong G$, và $h_n(S^0) = 0$ với $n \ne 0$.

*Đĩa.* Cho $k \ge 1$, và cho $p \in S^{k-1}$. Hợp $\{ p \} \to S^{k-1} \to D^k$ cảm sinh các đẳng cấu, nên $h_n(S^{k-1}) \to h_n(D^k)$ là toàn ánh và chẻ ra, với hạt nhân $\tilde{h}_n(S^{k-1})$. Mỗi ánh xạ $h_n(D^k) \to h_n(D^k, S^{k-1})$ bằng $0$, và dãy của cặp cho $h_n(D^k, S^{k-1}) \cong \tilde{h}_{n-1}(S^{k-1})$.

*Mặt cầu.* Cho $N$ là cực bắc của $S^k$, $A = S^k \setminus N$, và $Z = \{ x_{k+1} < 0 \}$. Bao đóng của $Z$ nằm trong tập mở $A$. Cắt bỏ cho $h_n(D_+, D_+ \setminus N) \cong h_n(S^k, A)$, trong đó $D_+$ là nửa mặt cầu đóng trên. Tập $A$ co rút được, nên như với đĩa, $h_n(S^k, A) \cong \tilde{h}_n(S^k)$. Phép nhúng $(D_+, S^{k-1}) \to (D_+, D_+ \setminus N)$ là ánh xạ đồng nhất trên $D_+$ và là một tương đương đồng luân $S^{k-1} \to D_+ \setminus N$. Bổ đề năm áp dụng cho hai dãy của các cặp cho $h_n(D_+, S^{k-1}) \cong h_n(D_+, D_+ \setminus N)$. Vậy $\tilde{h}_n(S^k) \cong h_n(D^k, S^{k-1}) \cong \tilde{h}_{n-1}(S^{k-1})$.

Theo quy nạp, $h_n(D^k, S^{k-1}) \cong G$ khi $n = k$ và bằng $0$ trong các trường hợp khác. Với $k \ge 1$, $h_n(S^k) \cong G$ khi $n = 0$ và $n = k$, và $h_n(S^k) = 0$ trong các trường hợp khác. Đây là chứng minh của Mục 7.4, với các tiên đề thay cho các xích.

2. Lời giải của @exr:exc-mv-from-excision chỉ dùng ba sự kiện: các dãy của các cặp $(B, A \cap B)$ và $(X, A)$ là khớp, phép nhúng cho một biểu đồ bậc thang giao hoán, và ánh xạ cắt bỏ là một đẳng cấu. Các tiên đề cho cả ba. Với hai chỏm mở $U$ và $V$ của $S^k$, điều này cho một dãy khớp $\cdots \to h_n(U \cap V) \to h_n(U) \oplus h_n(V) \to h_n(S^k) \to h_{n-1}(U \cap V) \to \cdots$.

3. *Hợp rời.* Với $X = P \sqcup Q$, trong đó $P$ và $Q$ mở, ý 2 với $U \cap V = \varnothing$ cho $h_n(P \sqcup Q) \cong h_n(P) \oplus h_n(Q)$. Ở đây $h_n(\varnothing) = 0$, suy ra từ dãy của cặp $(\varnothing, \varnothing)$. Bổ đề năm áp dụng cho các dãy của các cặp mở rộng điều này cho các cặp $(P \sqcup Q, A \sqcup B)$.

*Các ô.* Cho $V$ là $X^k$ bỏ đi các quả cầu mở nhỏ $B_x$ quanh trọng tâm của các đơn hình $k$ chiều, và cho $B'_x$ là các quả cầu mở có bán kính gấp đôi. Phép chiếu xuyên tâm làm $X^{k-1}$ thành một co rút biến dạng của $V$. Vậy theo bổ đề năm, $h_n(X^k, X^{k-1}) \cong h_n(X^k, V)$. Cắt bỏ $Z = X^k \setminus \bigcup_x B'_x$, tập này đóng và nằm trong phần trong của $V$. Việc này để lại cặp $\bigsqcup_x (B'_x, B'_x \setminus B_x)$. Ánh xạ đặc trưng $\sigma_x$ là một phép đồng phôi gần trọng tâm, nên cùng các bước trong $(\Delta^k, \partial \Delta^k)$ cho $h_n(\Delta^k, \partial \Delta^k) \cong h_n(B'_x, B'_x \setminus B_x)$. Cùng với các hợp rời, $h_n(X^k, X^{k-1})$ là tổng trực tiếp, theo các đơn hình $k$ chiều, của các bản sao của $h_n(\Delta^k, \partial \Delta^k) \cong h_n(D^k, S^{k-1})$. Mỗi bước dùng tiên đề đồng luân, tính khớp, định lý cắt bỏ hoặc bổ đề năm, và không dùng xích nào.
:::
