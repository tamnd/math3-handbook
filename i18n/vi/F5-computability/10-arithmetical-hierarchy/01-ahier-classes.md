---
title: "Các quan hệ Sigma-n và Pi-n"
source: content/F5-computability/10-arithmetical-hierarchy/01-ahier-classes.md
source_hash: "e0ccf4d9"
translator: agent
reviewed_by: ""
---

Một tập c.e. có dạng $\{ x : \exists y \, R(x, y) \}$ với $R$ quyết định được. Tập toàn phần cần $\forall x \, \exists s$ đứng trước vị từ $T$ của Kleene (@def:murec-t-predicate).

::: definition def:ahier-sigma-n (Các quan hệ $\Sigma_n$ và $\Pi_n$)
Cho $n \ge 1$. Một quan hệ $R \subseteq \mathbb{N}^k$ là một **quan hệ $\Sigma_n$** nếu có một quan hệ quyết định được $D \subseteq \mathbb{N}^{k + n}$ với
$$ R(x) \iff \exists y_1 \, \forall y_2 \, \exists y_3 \cdots \mathsf{Q} y_n \; D(x, y_1, \dots, y_n) $$
với mọi $x \in \mathbb{N}^k$. Ở đây $n$ lượng từ luân phiên nhau, và $\mathsf{Q}$ là $\exists$ khi $n$ lẻ và là $\forall$ khi $n$ chẵn. Một **quan hệ $\Pi_n$** là một quan hệ có cùng dạng nhưng các lượng từ bắt đầu bằng $\forall$. Một **quan hệ $\Delta_n$** là một quan hệ vừa là $\Sigma_n$ vừa là $\Pi_n$. Một tập $A \subseteq \mathbb{N}$ là một **tập số học** nếu nó là $\Sigma_n$ với một $n$ nào đó.
:::

::: lean def:ahier-sigma-n
:::

Các lớp $\Sigma_n$, $\Pi_n$ và $\Delta_n$ tạo thành **phân cấp số học** (@fig:ahier-opening). Đẩy $\neg$ qua các lượng từ cho thấy phần bù của các quan hệ $\Sigma_n$ là $\Pi_n$. Một lượng từ trên một biến mới, đặt ở cuối hoặc ở đầu, cho thấy $\Sigma_n \cup \Pi_n \subseteq \Delta_{n + 1}$.

Các tập $\Sigma_1$ chính là các tập c.e. (@thm:cenum-equivalent-forms), và các tập $\Delta_1$ chính là các tập quyết định được (@thm:cenum-complement). Điều tương tự đúng trên $\mathbb{N}^k$ qua hàm ghép cặp (@alg:rgm-pair). Một quan hệ $\Sigma_0$ hay $\Pi_0$ nghĩa là một quan hệ quyết định được.

## Thu gọn

::: proposition prop:ahier-contraction (Thu gọn)
1. Nếu $D$ quyết định được thì $\exists y \, \exists z \, D(x, y, z) \iff \exists w \, D(x, \pi_1(w), \pi_2(w))$ và $\forall y \, \forall z \, D(x, y, z) \iff \forall w \, D(x, \pi_1(w), \pi_2(w))$, với phần thân quyết định được. Vậy $n$ khối lượng từ cùng loại luân phiên nhau đứng trước một quan hệ quyết định được định nghĩa một quan hệ $\Sigma_n$ khi khối đầu tiên là $\exists$, và một quan hệ $\Pi_n$ khi khối đầu tiên là $\forall$.
2. Một quan hệ là $\Sigma_n$ khi và chỉ khi nó được định nghĩa trong $\mathfrak{N}$ bởi một công thức có $n$ khối lượng từ không bị chặn luân phiên nhau, khối đầu tiên là $\exists$, đứng trước một công thức bị chặn (@def:pa-delta-zero). Điều tương tự đúng cho $\Pi_n$ với khối đầu tiên là $\forall$.
:::

::: proof
Phần 1: $(y, z)$ chạy khắp $\mathbb{N}^2$ khi và chỉ khi $w = \pi(y, z)$ chạy khắp $\mathbb{N}$, và $\pi_1$ và $\pi_2$ tính được.

Phần 2, từ phải sang trái: một công thức bị chặn định nghĩa một quan hệ quyết định được (@alg:pa-delta-zero), và phần 1 gộp mỗi khối lại. Từ trái sang phải: cho $R(x) \iff \exists y_1 \cdots \mathsf{Q} y_n \, D(x, y)$ với $D$ quyết định được. Khi đó $D$ và $\neg D$ là c.e., nên theo @thm:ginc-ce-sigma-one có các công thức bị chặn $\theta$ và $\theta'$ cùng các khối $u = (u_1, \dots, u_m)$ và $v = (v_1, \dots, v_l)$ với
$$ D(x, y) \iff \mathfrak{N} \models \exists u_1 \cdots \exists u_m \, \theta(x, y, u) \iff \mathfrak{N} \models \forall v_1 \cdots \forall v_l \, \neg \theta'(x, y, v). $$
Nếu $\mathsf{Q}$ là $\exists$, hãy đặt khối $\exists u$ cùng $\theta$ vào chỗ của $D$; nếu $\mathsf{Q}$ là $\forall$, hãy đặt khối $\forall v$ cùng $\neg \theta'$. Khối mới nhập vào khối cuối cùng, và công thức có $n$ khối. Với $\Pi_n$, chứng minh hoàn toàn tương tự.
:::

::: lean prop:ahier-contraction
:::

Bên trong một công thức, công thức bị chặn $z + z = (x + y) \cdot S(x + y) + (y + y)$ nói rằng $z = \pi(x, y)$, và nó thu gọn một khối (@fig:ahier-prefixes).

::: algorithm alg:ahier-classify (Mức của một công thức dạng tiền tố)
Đầu vào: một công thức $\varphi$ của $\mathcal{L}_A$. Đầu ra: mức của nó, hoặc “không có dạng này”.

1. Bóc các lượng từ không bị chặn ở đầu cho tới khi phần còn lại là bị chặn. Nếu một phép nối đứng đầu, xuất ra “không có dạng này”.
2. Nếu không bóc được lượng từ nào, xuất ra $\Delta_0$. Ngược lại, đếm số khối, chẳng hạn $n$, và xuất ra $\Sigma_n$ nếu khối đầu là $\exists$ và $\Pi_n$ nếu khối đầu là $\forall$.
:::

```go file=examples/F5/hier/classify.go region=classify
qs, _, err := Prefix(f)
if err != nil || len(qs) == 0 {
    return Level{}, err
}
l := Level{Sigma: qs[0].Kind == fol.Ex, N: 1}
for i := 1; i < len(qs); i++ {
    if qs[i].Kind != qs[i-1].Kind {
        l.N++ // a new block starts here
    }
}
return l, nil
```

Mức này chỉ là một cận trên: `Classify` đặt $\forall y \, \exists z \, (y < z \wedge x = x)$, công thức định nghĩa $\mathbb{N}$, ở mức $\Pi_2$.

::: figure fig:ahier-prefixes {fig=f5-ahier-prefixes width=1.0}
Mỗi khối lượng từ cùng loại là một hộp. Tiền tố $\exists \exists \forall \forall \exists$ có $3$ khối và là $\Sigma_3$.
:::

## Tính đóng

::: theorem thm:ahier-closure (Tính đóng)
Cho $n \ge 1$.

1. Nếu $R \subseteq \mathbb{N}^j$ là $\Sigma_n$ và $f \colon \mathbb{N}^k \to \mathbb{N}^j$ là hàm toàn phần tính được thì $\{ x : R(f(x)) \}$ là $\Sigma_n$. Vậy $A \le_m B \in \Sigma_n$ kéo theo $A \in \Sigma_n$.
2. $\Sigma_n$ đóng dưới $\wedge$, $\vee$, $\exists y$ và các lượng từ bị chặn $\forall y < z$ và $\exists y < z$.
3. $\Pi_n$ đóng dưới $\wedge$, $\vee$, $\forall y$ và các lượng từ bị chặn, còn $\Delta_n$ đóng dưới $\wedge$, $\vee$, $\neg$ và các lượng từ bị chặn.
:::

::: proof
Phần 1: $D(f(x), y)$ quyết định được.

Phần 2, với $\wedge$ và $\vee$: với các biến buộc phân biệt, $(\exists y_1 \forall y_2 \cdots D) \wedge (\exists u_1 \forall u_2 \cdots D')$ tương đương với $\exists y_1 \, \exists u_1 \, \forall y_2 \, \forall u_2 \cdots (D \wedge D')$, và @prop:ahier-contraction gộp các cặp. Một $\exists y$ ở đầu nhập vào khối đầu tiên.

Với các lượng từ bị chặn, ta chứng minh bằng quy nạp theo $n \ge 0$ rằng $\Sigma_n$ và $\Pi_n$ đóng dưới $\forall y < z$ và $\exists y < z$. Với $n = 0$, một chương trình kiểm tra $z$ trường hợp. Cho $n \ge 1$. Một quan hệ $\Sigma_n$ có dạng $\exists v \, P$ với $P$ thuộc $\Pi_{n - 1}$. Khi đó
$$ \forall y < z \, \exists v \, P(x, y, v) \iff \exists s \, \forall y < z \, P(x, y, \operatorname{entry}(s, y + 1)). $$
Từ trái sang phải, mã hóa các nhân chứng $v_0, \dots, v_{z - 1}$ thành một dãy $s$ (@thm:rgm-sequence-coding). Quan hệ $P(x, y, \operatorname{entry}(s, y + 1))$ là $\Pi_{n - 1}$ theo phần 1 và tính chất của phần bù (trực tiếp khi $n = 1$), và $\forall y < z$ của nó cũng vậy theo giả thiết quy nạp. Ngoài ra $\exists y < z \, \exists v \, P \iff \exists v \, \exists y < z \, P$, là $\Sigma_n$ theo giả thiết quy nạp cho $\Pi_{n - 1}$. Trường hợp $\Pi_n$ là trường hợp đối ngẫu, qua phần bù.

Phần 3 suy ra từ phần 2 qua phần bù.
:::

::: lean thm:ahier-closure
:::

::: check chk:ahier-classes
1. @alg:ahier-classify cho $\forall x \, \forall y \, \exists z \, \exists w \, (x + y < z \cdot w)$ mức nào?
2. $\{ e : W_e \ne \emptyset \}$ có phải là một tập $\Sigma_1$ không? Hãy viết các lượng từ.
3. Vì sao chứng minh của @thm:ahier-closure cần dãy $s$ cho $\forall y < z \, \exists v$?
:::
