---
title: Lời giải
source: content/G1-topology/11-complete-baire/solutions.md
source_hash: "e1ab0858"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cplt-recall
1. Không: dãy $1/n$ là một dãy Cauchy không có giới hạn trong $(0, \infty)$. Không gian này khả mêtric đầy đủ, vì $\log$ là một phép đồng phôi lên $\mathbb{R}$.
2. Có. Mêtric $|\arctan x - \arctan y|$ trên $\mathbb{R}$ không đầy đủ, còn $\mathbb{R}$ đầy đủ với mêtric thông thường của nó.
3. Nếu $(x_k, f(x_k)) \to (x, y)$ thì qua giới hạn $y \, x (1 - x) = 1$, nên $0 < x < 1$ và $y = f(x)$. Đồ thị của $1/x$ trên $(0, 1)$ không đóng: các điểm $(x, 1/x)$ của nó dần tới $(1, 1)$ khi $x \to 1$, nên đầu mút tại $1$ vẫn không đầy đủ.
:::

::: answer chk:cplt-gdelta
1. $[0, 1) = \bigcap_n (-1/n, 1)$.
2. Ở đây $F = (-\infty, 0]$ và $d(x, F) = x$, nên $\rho(x, y) = |x - y| + |1/x - 1/y|$.
3. Các số vô tỉ trong $[0, 1]$ là giao của các tập mở $[0, 1] \setminus \{ q \}$ của không gian đầy đủ $[0, 1]$, nên chúng khả mêtric đầy đủ theo @thm:cplt-alexandrov. Các số hữu tỉ trong $[0, 1]$ thì không: các tập thu được bằng cách bỏ đi một số hữu tỉ là đếm được các tập mở trù mật với giao rỗng, trái với @cor:cplt-baire.
:::

::: answer chk:cplt-polish
1. Chỗ khác nhau đầu tiên ở chỉ số $2$, nên $d(x, y) = 2^{-2} = 1/4$.
2. Không. Các điểm $(2, 5, m, 0, 0, \dots)$ với $m \in \mathbb{N}$ cách nhau $1/4$, nên không có dãy con nào hội tụ.
3. $1/x = (7 + \sqrt{2})/3 \approx 2.80$, nên $a_1 = 2$. Khi đó $1/x - 2 = (1 + \sqrt{2})/3$, và nghịch đảo của nó là $3/(1 + \sqrt{2}) = 3 (\sqrt{2} - 1) \approx 1.24$, nên $a_2 = 1$.
:::

::: answer chk:cplt-baire
1. Có. Đây là một không gian Hausdorff, và mỗi điểm $\alpha$ nằm trong tập compact mở $[0, \alpha]$, nên nó compact địa phương, và áp dụng được @thm:cplt-baire-lch. Nó không khả mêtric, nên không áp dụng được @cor:cplt-baire.
2. Ở bước chọn $V_{n + 1}$: tập $V_n \cap U_{n + 1}$ phải mở thì mới chứa được một tập mở có bao đóng nằm bên trong nó.
3. Tập $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ trong $\mathbb{R}$. Mỗi điểm $1/n$ là điểm cô lập, còn $0$ thì không.
:::

::: answer chk:cplt-uniform
1. Nó chứa $U_1$, vì $|x - y| < 1$ cho $|x - y| < 1 + |x|$, và một tập chứa một lân cận đều là một lân cận đều.
2. $U_V = \{ (x, y) : |y - x| < 1 \}$, tức là tập $U_1$ của mêtric $|x - y|$.
3. Có, khi $X$ khác rỗng. Họ này là một bộ lọc trên $X \times X$. Mỗi phần tử chứa $\Delta_X$, nghịch đảo của một tập như vậy chứa $\Delta_X$, và $V = \Delta_X$ có $V \circ V = \Delta_X$. Vì $\Delta_X[x] = \{ x \}$ nên tôpô là rời rạc.
:::

## Bài tập

::: solution exr:cplt-which-gdelta
1. $[0, 1) = \bigcap_n (-1/n, 1)$ là một tập $G_\delta$, nên nó khả mêtric đầy đủ theo @thm:cplt-alexandrov.
2. $\mathbb{Z}$ đóng, nên nó là một tập $G_\delta$, và nó đầy đủ.
3. Bao đóng $K = \{ 0 \} \cup \{ 1/n \}$ là đóng, và tập đã cho là $K \cap (\mathbb{R} \setminus \{ 0 \})$, giao của một tập $G_\delta$ và một tập mở. Vậy nó là một tập $G_\delta$. Tôpô của nó là rời rạc, và mêtric rời rạc là đầy đủ.
4. Tập này đếm được, và không điểm nào của nó là điểm cô lập. Chứng minh của @prop:baire-rationals trong không gian đầy đủ $[0, 1]$ cho thấy nó không phải là một tập $G_\delta$, và khi đó @thm:cplt-gdelta-converse cho thấy nó không khả mêtric đầy đủ.
:::

::: solution exr:cplt-sqrt2
Ta có $(\sqrt{2} - 1)(\sqrt{2} + 1) = 1$, nên $1/(\sqrt{2} - 1) = 2 + (\sqrt{2} - 1)$. Vậy $a_1 = 2$, và thuật toán tiếp tục với chính số đó. Mọi thương riêng đều bằng $2$, và $\Phi(x) = \sqrt{2} - 1$ với $x = (1, 1, 1, \dots)$.
:::

::: solution exr:cplt-discrete-uniformity
Một bộ lọc $\mathcal{F}$ là một bộ lọc Cauchy khi nó chứa một tập $A$ với $A \times A \subseteq \Delta_X$, tức là một tập $A = \{ x \}$. Khi đó $\mathcal{F}$ là bộ lọc các tập chứa $x$. Nó hội tụ tới $x$, vì tôpô là rời rạc. Vậy $X$ đầy đủ.
:::

::: solution exr:cplt-interval-metric
Ở đây $F = (-\infty, 0] \cup [1, \infty)$ và $d(x, F) = \min(x, 1 - x)$, nên
$$ \rho(x, y) = |x - y| + \left| \frac{1}{\min(x, 1 - x)} - \frac{1}{\min(y, 1 - y)} \right| . $$
Với $n \ge 1$, cả hai điểm đều không vượt quá $1/2$, nên $\rho(2^{-n}, 2^{-n - 1}) = 2^{-n - 1} + |2^n - 2^{n + 1}| = 2^{-n - 1} + 2^n$. Số này không nhỏ hơn $2$, nên dãy đã cho không phải là một dãy Cauchy đối với $\rho$.
:::

::: solution exr:cplt-closed-polish
Một tập con đóng của một không gian mêtric đầy đủ là đầy đủ, và một tập con mở là khả mêtric đầy đủ theo @thm:cplt-open-subset. Một không gian con của một không gian mêtric khả li là khả li, vì không gian đó thỏa tiên đề đếm được thứ hai (@prop:metz-necessary). Cho $X = \{ x_1, x_2, \dots \}$ đếm được, khác rỗng và không có điểm cô lập. Các tập $X \setminus \{ x_n \}$ là mở và trù mật, và giao của chúng là rỗng, trái với @cor:cplt-baire.
:::

::: solution exr:cplt-product-polish
Cho $(x^{(m)})$ là một dãy Cauchy đối với $D$. Vì $D \ge 2^{-n} \min(d_n, 1)$, mỗi dãy tọa độ $(x^{(m)}_n)_m$ là một dãy Cauchy đối với $d_n$, và hội tụ tới một $x_n$ nào đó. Vậy $x^{(m)} \to x$ theo từng tọa độ, nên theo tôpô tích, và do đó theo $D$ nhờ @thm:metz-countable-product. Về tính khả li, lấy các tập đếm được trù mật $Q_n \subseteq X_n$ và các điểm $a_n \in X_n$. Các điểm có $x_n \in Q_n$ với $n \le k$ và $x_n = a_n$ với $n > k$, với mọi $k$, tạo thành một tập đếm được. Tập này gặp mỗi tập mở cơ sở, vì một tập như vậy chỉ ràng buộc hữu hạn tọa độ.
:::

::: solution exr:cplt-open-baire
Cho $V$ mở trong một không gian Baire $X$, và cho $U_n$ là các tập mở trù mật của $V$. Đặt $W_n = U_n \cup (X \setminus \overline{V})$. Mỗi $W_n$ là mở. Nó trù mật: một tập mở $O$ gặp $V$ thì gặp $U_n$, còn một tập mở không gặp $V$ thì không gặp $\overline{V}$, nên nó nằm trong $W_n$. Vậy $\bigcap_n W_n$ trù mật trong $X$. Một tập mở khác rỗng $O \subseteq V$ gặp giao này, và các điểm của $V$ nằm trong $W_n$ thì nằm trong $U_n$. Vậy $\bigcap_n U_n$ trù mật trong $V$.

Một không gian con đóng không nhất thiết là một không gian Baire. Cho $X = (\mathbb{Q} \times \{ 0 \}) \cup (\mathbb{R} \times (0, 1))$. Tập mở $D = \mathbb{R} \times (0, 1)$ khả mêtric đầy đủ và trù mật trong $X$. Nếu $U_n$ là các tập mở trù mật của $X$ thì các tập $U_n \cap D$ mở và trù mật trong $D$, nên giao của chúng trù mật trong $D$, và do đó trong $X$. Vậy $X$ là một không gian Baire. Không gian con đóng $\mathbb{Q} \times \{ 0 \}$ của nó là một bản sao của $\mathbb{Q}$, mà $\mathbb{Q}$ không phải là một không gian Baire.
:::

::: solution exr:cplt-lean
Mathlib có định lý Baire cho mỗi `BaireSpace` dưới tên `dense_iInter_of_isOpen`, và định lý về các tập con $G_\delta$ của không gian Ba Lan dưới tên `IsGδ.polishSpace`.

```lean
import Mathlib

open Topology

theorem cplt_baire {X : Type*} [TopologicalSpace X] [BaireSpace X] (U : ℕ → Set X)
    (ho : ∀ n, IsOpen (U n)) (hd : ∀ n, Dense (U n)) : Dense (⋂ n, U n) :=
  dense_iInter_of_isOpen ho hd

theorem cplt_gdelta_polish {X : Type*} [TopologicalSpace X] [PolishSpace X] {s : Set X}
    (hs : IsGδ s) : PolishSpace s :=
  hs.polishSpace

#print axioms cplt_baire
#print axioms cplt_gdelta_polish
```

Hai dòng cuối in ra:

```text
'cplt_baire' depends on axioms: [propext, Classical.choice, Quot.sound]
'cplt_gdelta_polish' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Cả hai chứng minh đều dùng `Classical.choice`. Chứng minh của định lý Baire chọn một tập mở ở mỗi bước, và chứng minh của @thm:cplt-alexandrov chọn các tập mở $U_n$ có giao là $G$ và một mêtric đầy đủ $d$.
:::

::: solution exr:cplt-uniform-topology
1. Tập rỗng và $X$ là mở. Hợp của các tập mở là mở. Nếu $U_1[x] \subseteq O_1$ và $U_2[x] \subseteq O_2$ thì $(U_1 \cap U_2)[x] \subseteq O_1 \cap O_2$, và $U_1 \cap U_2$ là một lân cận đều.
2. Cho $O$ là tập các điểm $y$ có $W[y] \subseteq U[x]$ với một lân cận đều $W$ nào đó. Mỗi $y \in O$ nằm trong $U[x]$, vì $y \in W[y]$. Tập $O$ là mở: nếu $W[y] \subseteq U[x]$ và $W' \circ W' \subseteq W$ thì mỗi $z \in W'[y]$ có $W'[z] \subseteq W[y] \subseteq U[x]$, nên $W'[y] \subseteq O$. Cuối cùng, $x \in O$, với $W = U$. Vậy $x$ nằm trong tập mở $O \subseteq U[x]$.
3. Một tập mở chứa $x$ thì chứa một $U[x]$ nào đó. Ngược lại, mỗi tập $N \supseteq U[x]$ chứa tập mở $O$ của phần 2, tập này chứa $x$. Vậy hai loại lân cận trùng nhau.
:::

::: solution exr:cplt-nn-sigma-compact
1. Cho $K$ compact. Nó đóng, vì $\mathcal{N}$ là một không gian Hausdorff. Phép chiếu lên tọa độ $n$ liên tục, nên nó ánh xạ $K$ lên một tập con compact của không gian rời rạc $\mathbb{N}$, tập này hữu hạn; gọi $b_n$ là phần tử lớn nhất của nó. Ngược lại, nếu $K$ đóng và bị chặn bởi $b$ thì $K$ là một tập con đóng của $\prod_n \{ 0, \dots, b_n \}$, tập này compact theo @thm:tych-tychonoff. Vậy $K$ compact.
2. Một tập mở khác rỗng chứa một tập trụ $N_s$ với $s$ có độ dài $k$, và tọa độ $k$ không bị chặn trên $N_s$. Vậy một tập compact có phần trong rỗng, và vì nó đóng nên nó là tập không đâu trù mật. Nếu $\mathcal{N} = \bigcup_n K_n$ với mỗi $K_n$ compact thì các tập $\mathcal{N} \setminus K_n$ là mở và trù mật với giao rỗng, trái với @cor:cplt-baire.
:::

::: solution exr:cplt-irrationals-nn
Các tập $\mathbb{P} \cap (k, k + 1)$ với $k \in \mathbb{Z}$ là mở trong $\mathbb{P}$ và phủ nó. Trên mỗi tập đó $\lfloor x \rfloor = k$ là hằng, nên $x \mapsto (\lfloor x \rfloor, x - \lfloor x \rfloor)$ liên tục. Ánh xạ ngược $(k, t) \mapsto k + t$ của nó liên tục. Vậy $\mathbb{P} \cong \mathbb{Z} \times (\mathbb{P} \cap (0, 1)) \cong \mathbb{Z} \times \mathcal{N}$, theo @thm:cplt-nn-irrationals. Một song ánh $\mathbb{Z} \to \mathbb{N}$ là một phép đồng phôi giữa các không gian rời rạc, và $(k, x) \mapsto (k, x_0, x_1, \dots)$ là một phép đồng phôi $\mathbb{N} \times \mathcal{N} \to \mathcal{N}$: nó ánh xạ các tập cơ sở $\{ k \} \times N_s$ lên các tập trụ $N_{k s}$.
:::

::: solution exr:cplt-cantor-nn
Với mỗi $N$, tập các $y \in C$ có $y_n = 1$ với một $n \ge N$ nào đó là một hợp các tập trụ, nên nó mở, và $C_\infty$ là giao của các tập này. Gọi ánh xạ đó là $\psi$. Mỗi $y \in C_\infty$ tách được theo đúng một cách thành các khối $0^{k} 1$, nên $\psi$ là một song ánh lên $C_\infty$. $k + 1$ số hạng đầu của $x$ xác định $x_0 + \dots + x_k + k + 1$ số hạng đầu của $\psi(x)$. Vậy $\psi$ liên tục. Ngược lại, $k + 1$ số hạng đầu của $\psi^{-1}(y)$ chỉ phụ thuộc vào phần của $y$ tính đến số hạng bằng $1$ thứ $k + 1$ của nó. Mỗi $z \in C_\infty$ trùng với $y$ trên phần này có cùng $k + 1$ khối đầu. Vậy $\psi^{-1}$ liên tục.
:::

::: solution exr:cplt-alexandroff-paper
Ghi chú đó chỉ ra rằng một tập con $G_\delta$ của một không gian mêtric khả li đầy đủ đồng phôi với một không gian mêtric đầy đủ. Theo ngôn ngữ của chương này, một tập con $G_\delta$ của một không gian Ba Lan là không gian Ba Lan. Chứng minh của @thm:cplt-alexandrov không dùng tính khả li, và kết quả của nó là dạng tổng quát của Hausdorff. Kết quả không còn đúng cho các tập $F_\sigma$. Tập $\mathbb{Q}$ là hợp đếm được của các tập đóng $\{ q \}$, nên nó là một tập $F_\sigma$ của $\mathbb{R}$, và nó không khả mêtric đầy đủ theo @prop:cplt-rationals.
:::

::: solution exr:cplt-weil-paper
Cho $F$ đóng trong một không gian đều đầy đủ $X$; các lân cận đều của nó là các tập $U \cap (F \times F)$. Cho $\mathcal{G}$ là một bộ lọc Cauchy trên $F$. Các tập $A \subseteq X$ chứa một phần tử của $\mathcal{G}$ tạo thành một bộ lọc Cauchy trên $X$, bộ lọc này hội tụ tới một $x$ nào đó. Mỗi lân cận của $x$ chứa một phần tử của $\mathcal{G}$, nên nó gặp $F$, và $x \in \overline{F} = F$. Vậy $\mathcal{G} \to x$ trong $F$.

Cho $A$ đầy đủ, nằm trong một không gian có tôpô Hausdorff, và cho $x \in \overline{A}$. Các tập $N \cap A$, với $N$ là một lân cận của $x$, khác rỗng và tạo thành một cơ sở lọc trên $A$. Bộ lọc của nó là một bộ lọc Cauchy: với một lân cận đều $U$, lấy một $V$ đối xứng với $V \circ V \subseteq U$, khi đó $(V[x] \cap A)^2 \subseteq U$. Vậy nó hội tụ tới một $a \in A$ nào đó. Nếu $a \ne x$, lấy các lân cận rời nhau $N_a$ của $a$ và $N_x$ của $x$. Bộ lọc chứa một tập nằm trong $N_a$ và chứa tập $N_x \cap A$, nên nó chứa giao của chúng, mà giao này rỗng. Điều này không thể xảy ra, nên $x = a \in A$.
:::

::: solution exr:cplt-baire-thesis
1. $F_N$ là giao của các tập đóng $\{ x : |f_m(x) - f_n(x)| \le \varepsilon \}$ với $m, n \ge N$. Với mỗi $x$, dãy $f_n(x)$ hội tụ, nên nó là một dãy Cauchy, và $x \in F_N$ với một $N$ nào đó.
2. Tập $O_\varepsilon$ là mở. Cho $W$ khác rỗng và mở. Theo @exr:cplt-open-baire, $W$ là một không gian Baire, và nó là hợp của các tập $W \cap F_N$, đóng trong $W$. Nếu không tập nào có điểm trong thì các phần bù của chúng trong $W$ sẽ là các tập mở trù mật của $W$ với giao rỗng. Vậy một tập $W \cap F_N$ nào đó chứa một tập mở khác rỗng, tập này nằm trong phần trong của $F_N$. Vậy $W$ gặp $O_\varepsilon$. Cho $x$ nằm trong phần trong $G$ của $F_N$. Với $y \in G$, cho $m \to \infty$ trong $|f_m(y) - f_N(y)| \le \varepsilon$; khi đó $|f(y) - f_N(y)| \le \varepsilon$. Vì $f_N$ liên tục nên có một lân cận $G' \subseteq G$ của $x$ với $|f_N(y) - f_N(x)| < \varepsilon$ trên $G'$. Trên $G'$ ta được $|f(y) - f(x)| \le 3 \varepsilon$.
3. Tại một điểm của $\bigcap_k O_{1/k}$, với mỗi $k$ hàm $f$ biến thiên không quá $3/k$ trên một lân cận. Vậy $f$ liên tục tại đó. Tập này là giao đếm được của các tập mở trù mật, nên nó trù mật.
:::
