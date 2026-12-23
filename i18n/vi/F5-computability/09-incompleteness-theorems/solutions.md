---
title: Lời giải
source: content/F5-computability/09-incompleteness-theorems/solutions.md
source_hash: "808570e1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ginc-sigma-one
1. Không, nó bắt đầu bằng một lượng từ $\forall$ bị chặn. Nhưng nó tương đương với công thức bị chặn $\forall x < \bar{5} \, \exists y < \bar{6} \, (x + y = \bar{5})$, vì $y \leq 5$.
2. Có. Đó là một câu $\Sigma_1$ đúng với nhân chứng $\bar{2}$, và $S(\bar{2})$ là số hạng số $\bar{3}$.
3. Không. Nó sai trong $\mathfrak{N}$, và $\mathfrak{N} \models \mathsf{Q}$. Thậm chí Q1 bác bỏ nó.
:::

::: answer chk:ginc-definable
1. $5$: một cho nhãn $\ell(0)$ và một cho mỗi thanh ghi trong $4$ thanh ghi.
2. Một lệnh dừng không có cấu hình kế tiếp. Một thành phần tuyển cho nó sẽ cho phép một lần chạy đã dừng tiếp tục với cấu hình bất kỳ, và khi đó $\mathrm{Fin}$ có thể đọc ra một đầu ra sai.
3. Không. Một tập $\Sigma_1$ là c.e. theo @thm:ginc-ce-sigma-one, còn $\overline{K}$ không là c.e. (@prop:cenum-k-ce).
:::

::: answer chk:ginc-representability
1. Dùng Q5 hai lần và Q4: $a + S(S(0)) = S(a + S(0)) = S(S(a + 0)) = S(S(a))$. Với $\bar{2} + a$, phép đệ quy của Q5 sẽ phải chạy trên $a$, điều này cần quy nạp.
2. Nó khiến $\theta(\bar{n}, u, \bar{j})$ buộc $u$ là một trong các $\bar{0}, \dots, \bar{j}$. Khi đó $\mathsf{Q}$ kiểm tra hữu hạn trường hợp, thay vì phải đối mặt với một $u$ không chuẩn.
3. Phần 2 với $n = 3$ cho $x \preceq \bar{3}$ hoặc $\bar{3} \preceq x$. Trong trường hợp thứ nhất, $x$ là một trong các $\bar{0}, \dots, \bar{3}$ theo phần 1. Với $x = \bar{3}$, $\bar{0} + x = \bar{3}$; với $x = \bar{k}$ và $k \leq 2$, $\overline{2 - k} + \bar{k} = \bar{2}$ theo @prop:pa-numerals.
:::

::: answer chk:ginc-halting
1. Tính $\omega$-phi mâu thuẫn, mà phần 2 của @thm:inc-first cần để loại trừ $T \vdash \neg G_T$. Nó cũng cho phép tập tiên đề c.e. thay vì quyết định được.
2. Không, khi $T$ phi mâu thuẫn. Quy tắc cho trường hợp hòa chỉ để thuật toán xác định với mọi $T$.
3. Có. Chương trình $P_{22}$ không bao giờ dừng, nên $22 \notin K$.
:::

::: answer chk:ginc-undecidable
1. Không. Nó không quyết định được theo @prop:ginc-q-essentially, nhưng nó có những mở rộng phi mâu thuẫn quyết định được, chẳng hạn lý thuyết của một cấu trúc một phần tử.
2. Không có: $\mathsf{Q}$ không quyết định được một cách cốt yếu (@prop:ginc-q-essentially).
3. Công thức chọn ra $\mathbb{N}$ bên trong $\mathbb{Z}$ dùng các bình phương, và phép nhân của $\mathfrak{N}$ phải là thu hẹp của một phép toán định nghĩa được của $\mathbb{Z}$.
:::

::: answer chk:ginc-second
1. Không phải cả hai, như đã viết. Nó là $\neg \Box \bot$, và $\mathsf{PA}$ chứng minh $\Box \bot$ tương đương với một câu $\Sigma_1$ (@sec:ginc-second). Vậy $\mathrm{Con}_T$ tương đương trong $\mathsf{PA}$ với một câu $\Pi_1$.
2. Có. $T \vdash \Box H \to H$, nên $T \vdash H$ theo @thm:ginc-lob.
3. D1 và D2, mỗi điều kiện hai lần. D3 được dùng một lần.
:::

::: answer chk:ginc-tennenbaum
1. Để có $\bar{n} < N$ và $\bar{w} < N$ với mọi $n, w \in \mathbb{N}$, sao cho mọi nhân chứng chuẩn đều được tính dưới $N$.
2. $\bar{0}^{\mathfrak{M}}$ và $\bar{1}^{\mathfrak{M}}$ là các số cố định, và $\overline{n + 1}^{\mathfrak{M}} = \bar{n}^{\mathfrak{M}} +^{\mathfrak{M}} \bar{1}^{\mathfrak{M}}$ theo Q4 và Q5.
3. Có: $S^{\mathfrak{M}}(x) = x +^{\mathfrak{M}} \bar{1}^{\mathfrak{M}}$.
:::

## Bài tập

::: solution exr:ginc-is-sigma-one
1. $\Sigma_1$.
2. Không phải $\Sigma_1$, vì lượng từ $\forall$ bị chặn đứng đầu. Nó tương đương với công thức bị chặn $\forall z < y \, \exists u < S(y) \, (u + z = y)$, nên tương đương với một công thức $\Sigma_1$.
3. Không phải $\Sigma_1$; nó tương đương với công thức $\Pi_1$ $\forall u \, \neg (u \cdot u = x)$. Vì $u \leq u \cdot u$ với $u \geq 1$, nó cũng tương đương với công thức bị chặn $\forall u < S(x) \, \neg (u \cdot u = x)$.
4. Nó đúng với mọi $x$ trong $\mathfrak{N}$, nên nó tương đương với $x = x$, dù như đã viết thì nó không phải là $\Sigma_1$.
:::

::: solution exr:ginc-composite
Cho $\gamma(x)$ là $\exists y < x \, \exists z < x \, (\bar{1} < y \wedge \bar{1} < z \wedge x = y \cdot z)$; một phân tích $x = yz$ với $y, z > 1$ có $y, z < x$. Nó bị chặn, nên là $\Sigma_1$. Cả hai câu đều bị chặn và được quyết định bởi @prop:pa-delta-zero-absolute: $\gamma(\overline{91})$ đúng, với $91 = 7 \cdot 13$, và $\gamma(\overline{13})$ sai, vì $13$ là số nguyên tố.
:::

::: solution exr:ginc-two-plus-two
$\bar{2} + \bar{2} = \bar{2} + S(\bar{1}) = S(\bar{2} + \bar{1})$ theo Q5, $= S(S(\bar{2} + 0))$ theo Q5, $= S(S(\bar{2}))$ theo Q4. Số hạng cuối cùng là số hạng số $\bar{4}$.
:::

::: solution exr:ginc-search
$\pi(x, y) = T(x + y) + y$, nên các mã từ $0$ đến $5$ là các cặp có $x + y \leq 2$, và $6$ là $(3, 0)$, có tích bằng $0$. Mã $7$ là $(2, 1)$, cặp này thỏa mãn. Vậy `Search` tìm ra $(2, 1)$ tại $z = 7$, như bài kiểm thử `TestSearch` xác nhận. Nghiệm còn lại $(1, 2)$ có mã $8$.
:::

::: solution exr:ginc-factorial
Cho $\mathrm{Fact}(x, y)$ là
$$ \exists c \, \exists d \, \bigl( B(c, d, 0, \bar{1}) \wedge \forall i < x \, \exists u < S(c) \, \exists v < S(c) \, (B(c, d, i, u) \wedge B(c, d, S(i), v) \wedge v = u \cdot S(i)) \wedge B(c, d, x, y) \bigr) . $$
Nó nói rằng $c$ và $d$ mã hóa một dãy bắt đầu bằng $1$, ở mỗi bước nhân với $i + 1$ và kết thúc bằng $y$ tại vị trí $x$; một dãy như vậy là $0!, 1!, \dots, x!$. Theo @thm:inc-beta, dãy này có một mã. Các cận $S(c)$ là đúng vì $\beta(c, d, i) \leq c$.
:::

::: solution exr:ginc-q-theorems-ce
$\mathsf{Q}$ có tám tiên đề, nên các định lý của nó là c.e. theo @thm:cenum-theories. Chúng không quyết định được theo phần 1 của @thm:ginc-undecidable, vì $\mathfrak{N} \models \mathsf{Q}$. Các câu bị bác bỏ tạo thành nghịch ảnh của tập các định lý qua $\sigma \mapsto \neg \sigma$, nên chúng là c.e. Chúng không quyết định được, vì $\mathsf{Q} \vdash \sigma$ khi và chỉ khi $\mathsf{Q}$ bác bỏ $\neg \sigma$.
:::

::: solution exr:ginc-pi-one
Cho $S(a) = a$ và $S(b) = b$. Với $y \in \mathbb{N}$, cho $a + y = a$ và $b + y = b$, và với mọi $x$, cho $x + a = b$ và $x + b = a$. Cho $x \cdot 0 = 0$, $a \cdot y = b$ và $b \cdot y = a$ với $y \neq 0$, $0 \cdot a = 0 \cdot b = 0$, và $n \cdot a = a$, $n \cdot b = b$ với $n \geq 1$. Định nghĩa $<$ bằng Q8. Trên $\mathbb{N}$, các phép toán là các phép toán thông thường.

Q1 đến Q3 đúng vì $a$ và $b$ được $S$ giữ cố định. Với Q5 khi $y = a$, cả hai vế đều là $b$, vì $S(b) = b$; khi $y = b$, cả hai đều là $a$. Với Q7 khi $y = a$: nếu $x = n \geq 1$ thì $n \cdot a + n = a + n = a$; nếu $x = a$ thì $a \cdot a + a = b + a = b = a \cdot a$; nếu $x = b$ thì $b \cdot a + b = a + b = a = b \cdot a$. Các trường hợp $y = b$ và $y \in \mathbb{N}$ tương tự. Vậy đây là một mô hình của $\mathsf{Q}$, và trong đó $\bar{0} + a = b \neq a$.
:::

::: solution exr:ginc-presburger-fails
Nó thất bại tại @prop:ginc-graph. Không có phép nhân thì không có hàm $\beta$, nên không công thức nào của phép cộng nói được về cả một lần chạy. Khi đó @thm:ginc-ce-sigma-one và @prop:ginc-rosser không có gì để bắt đầu. Thật ra mọi tập định nghĩa được trong $(\mathbb{N}, +)$ đều tuần hoàn từ một lúc nào đó (@prop:dfn-presburger-periodic). Vậy $K$, các tập $A$ và $B$, và tập các số chính phương không định nghĩa được ở đó.
:::

::: solution exr:ginc-self-inconsistent
Nếu $T$ mâu thuẫn thì $\mathsf{PA} \vdash \mathrm{Con}_{\mathsf{PA}}$, trái với @thm:inc-second, vì $\mathfrak{N} \models \mathsf{PA}$. Mỗi phép suy dẫn từ $\mathsf{PA}$ là một phép suy dẫn từ $T$, và $\mathsf{PA}$ chứng minh được điều này về các mã, nên $\mathsf{PA} \vdash \neg \mathrm{Con}_{\mathsf{PA}} \to \neg \mathrm{Con}_T$. Do đó $T \vdash \neg \mathrm{Con}_T$. Cuối cùng, $\mathrm{Con}_{\mathsf{PA}}$ đúng, nên $\mathfrak{N} \not\models T$.
:::

::: solution exr:ginc-lob-cases
Với $\bar{0} = \bar{0}$, có, vì $T$ chứng minh câu này. Với $\bot$, $\Box \bot \to \bot$ là $\mathrm{Con}_T$, và @thm:ginc-lob sẽ cho $T \vdash \bot$. Với $\mathrm{Con}_T$, định lý sẽ cho $T \vdash \mathrm{Con}_T$, trái với @thm:inc-second. Vậy chỉ có câu thứ nhất.
:::

::: solution exr:ginc-graph-sigma-one
Nếu $f$ được tính bởi $P$ thì $\mathrm{Graph}_P$ định nghĩa đồ thị của nó (@prop:ginc-graph). Ngược lại, một đồ thị $\Sigma_1$ là c.e. theo @thm:ginc-ce-sigma-one. Khi đó $f$ tính được: trên $x$, liệt kê đồ thị và xuất $y$ đầu tiên mà $(x, y)$ được liệt kê. Với một hàm toàn phần tính được $f$, đồ thị quyết định được: tính $f(x)$ và so sánh với $y$. Một đồ thị quyết định được là c.e., nên $f$ tính được.
:::

::: solution exr:ginc-represented-computable
Cho $\psi$ biểu diễn $f$. Trên đầu vào $n$, liệt kê các định lý của $\mathsf{Q}$ (@thm:cenum-theories) cho tới khi một câu $\psi(\bar{n}, \bar{m})$ xuất hiện, và xuất $m$. Nó xuất hiện với $m = f(n)$. Nếu nó xuất hiện với một $m \neq f(n)$ nào đó thì $\mathsf{Q} \vdash \bar{m} = \overline{f(n)}$, trong khi $\mathsf{Q} \vdash \bar{m} \neq \overline{f(n)}$ theo @prop:pa-numerals. Điều này không thể xảy ra, vì $\mathfrak{N} \models \mathsf{Q}$.
:::

::: solution exr:ginc-productive
Tập đó là c.e. theo @thm:cenum-theories, nên nó có một chỉ số $i$. $T$ chứng minh $\kappa(\bar{e})$ với mọi $e \in K$ và chỉ chứng minh các câu đúng, nên $W_i \subseteq \overline{K}$. Nếu $i \in W_i$ thì $\varphi_i(i)$ xác định, nên $i \in K$, mâu thuẫn. Vậy $i \notin W_i$, và do đó $i \notin K$. Như vậy $\neg \kappa(\bar{i})$ đúng, và $T$ không chứng minh nó.
:::

::: solution exr:ginc-lob-from-second
Cho $T' = T + \neg \varphi$. Nó phi mâu thuẫn, vì $T \nvdash \varphi$, và nó có tập tiên đề quyết định được. Từ giả thiết, $T' \vdash \neg \Box \varphi$, vì $T' \vdash \neg \varphi$. Theo định lý suy diễn được hình thức hóa, $T' \vdash \mathrm{Con}_{T'}$. Điều này mâu thuẫn với @thm:inc-second cho $T'$.
:::

::: solution exr:ginc-godel1931
Lấy $\mathrm{Prf}_T$ như trong @prop:ginc-derivability, và cho $\theta(x, y, w)$ là công thức bị chặn mà chứng minh của @thm:ginc-representability dựng cho nó, với đầu ra $\bar{1}$. Khi đó $\Box G$ kéo theo câu $\Sigma_1$ $\sigma = \exists x \, \exists w \, \theta(x, \overline{\ulcorner G \urcorner}, w)$, thành phần hội đầu tiên của $\psi$. Nếu $\sigma$ đúng thì có một $x$ mã hóa một phép suy dẫn của $G$. Bây giờ cho $T \vdash \neg G$. Khi đó $T \vdash \Box G$, nên $T \vdash \sigma$, và $\sigma$ đúng theo giả thiết. Vậy $T \vdash G$, và $T$ mâu thuẫn, nên nó chứng minh câu $\Sigma_1$ sai $\bar{0} = \bar{1}$.

Giả thiết này yếu hơn, đối với các câu mà chứng minh này dùng tới. Cho $T$ là $\omega$-phi mâu thuẫn, và cho $T$ chứng minh một câu sai $\exists x \, \exists w \, \theta(x, w)$ với $\theta$ bị chặn. Viết $x \sqsubseteq v$ thay cho $\exists u \, (x + u = v)$, và cho $\varphi(v) = \exists x \, \exists w \, (x \sqsubseteq v \wedge w \preceq v \wedge \theta(x, w))$. Khi đó $T \vdash \exists v \, \varphi(v)$, với $v = x + w$. Như trong @lem:ginc-order, $\mathsf{Q}$ chứng minh rằng $x \sqsubseteq \bar{n}$ và $w \preceq \bar{n}$ khiến $x$ và $w$ là các số hạng số $\bar{j}, \bar{k}$ với $j, k \leq n$. Mỗi $\theta(\bar{j}, \bar{k})$ sai và bị chặn, nên $\mathsf{Q} \vdash \neg \varphi(\bar{n})$ với mọi $n$, và $T$ không $\omega$-phi mâu thuẫn.

Với $T = \mathsf{PA} + \neg \mathrm{Con}_{\mathsf{PA}}$, phi mâu thuẫn theo @exr:ginc-self-inconsistent, cho $\theta(w)$ nói rằng $w$ mã hóa một phép suy dẫn của $\bot$ từ $\mathsf{PA}$. Khi đó $T \vdash \exists w \, \theta(w)$. Vì $\mathsf{PA}$ phi mâu thuẫn, mỗi $\theta(\bar{n})$ đều sai, và $T \vdash \neg \theta(\bar{n})$.
:::

::: solution exr:ginc-tennenbaum1959
Cho $q_0, q_1, \dots$ liệt kê $\mathbb{Q}$ không lặp lại, một cách tính được, và cho $\zeta(z)$ bằng $2z$ với $z \geq 0$ và bằng $-2z - 1$ với $z < 0$. Số $2n$ đại diện cho số chuẩn $n$, và $2 \pi(i, \zeta(z)) + 1$ đại diện cho phần tử $z$ của bản sao của $\mathbb{Z}$ tại $q_i$. Sắp các số chẵn theo $n$ và đặt chúng dưới các số lẻ. Đặt $(i, z)$ dưới $(i', z')$ khi $q_i < q_{i'}$, hoặc $i = i'$ và $z < z'$. Mỗi phép so sánh giải mã hai số và so sánh các số hữu tỉ, nên thứ tự này tính được. Kiểu của nó là $\mathbb{N}$ theo sau là $\mathbb{Q}$ bản sao của $\mathbb{Z}$.
:::

::: solution exr:ginc-compute
1. Các công thức có $76$, $115$ và $78$ nguyên tử $B$, và cả ba đều là $\Sigma_1$.
2. Trên $(2, 1)$, các lần chạy mất $t = 11$, $21$ và $8$ bước. Các số $d$ có $81$, $222$ và $55$ chữ số, và các số $c$ có $4891$, $29518$ và $2505$ chữ số.
3. Mọi phép kiểm tra đều qua, như `TestFormula` xác nhận.
:::

::: solution exr:ginc-lean-beta
```lean
example : Nat.beta (Nat.unbeta [2, 7, 1]) 1 = 7 := by
  have := Nat.beta_unbeta_coe [2, 7, 1] ⟨1, by decide⟩
  simpa using this
```

`Nat.unbeta` thực hiện bước 2 của @alg:ginc-witness: nó tìm mã của một danh sách. Mathlib gói cặp $(c, d)$ vào một số.
:::
