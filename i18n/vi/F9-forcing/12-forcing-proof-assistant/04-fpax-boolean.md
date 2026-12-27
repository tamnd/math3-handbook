---
title: "Các tập hợp với giá trị Boole"
source: content/F9-forcing/12-forcing-proof-assistant/04-fpax-boolean.md
source_hash: "5a14bcbb"
translator: agent
reviewed_by: ""
---

Lấy đại số $\mathbb{B} = \{0, a, b, 1\}$ có hai nguyên tử, vậy $b = \neg a$. Bây giờ ta lại vẽ các cây, và viết một phần tử của $\mathbb{B}$ ở mỗi cạnh. Đặt $\sigma = \{(\emptyset, a)\}$, $\check{1} = \{(\emptyset, 1)\}$ và $\tau = \{(\emptyset, 1), (\check{1}, b)\}$, như trong @fig:fpax-boolean-tree. Một cạnh là một lời hứa: “$\emptyset$ là một phần tử của $\sigma$, với giá trị $a$”. Tên $\sigma$ có là một phần tử của $\tau$ không?

::: figure fig:fpax-boolean-tree {fig=f9-fpax-boolean-tree width=0.7}
Các tên $\sigma$ và $\tau$ trên đại số $\{0, a, b, 1\}$. Giá trị của mỗi phần tử được ghi ở cạnh của nó. Dưới $\check{1}$ còn có một cạnh nữa.
:::

Hãy nghĩ đến hai thế giới, $a$ và $b$. Trong thế giới $a$, cả $\sigma$ và $\tau$ đều là $\{\emptyset\}$, nên $\sigma \notin \tau$. Trong thế giới $b$, ta có $\sigma = \emptyset$ và $\tau = \{\emptyset, 1\}$, nên $\sigma \in \tau$. Vậy phát biểu $\sigma \in \tau$ phải có giá trị $b$. Mục này tìm ra giá trị đó bằng một phép tính trong $\mathbb{B}$. Phép tính này dùng được cả cho một đại số không có nguyên tử, trong đó không có thế giới nào.

## Định nghĩa

Cho $\mathbb{B}$ là một đại số Boole đầy đủ (@def:fpos-complete-algebra) với $0 \ne 1$. Ta viết $x \Rightarrow y$ thay cho $\neg x \vee y$. Có một quy tắc được dùng ở mọi nơi:
$$ z \le (x \Rightarrow y) \quad \text{khi và chỉ khi} \quad z \wedge x \le y . $$ {#eq:fpax-implies}
Nếu $z \wedge x \le y$, thì $z = (z \wedge x) \vee (z \wedge \neg x) \le y \vee \neg x$. Chiều kia tương tự. Ta cũng dùng luật $x \wedge \bigvee S = \bigvee \{x \wedge s : s \in S\}$ của Mục 4.6.

::: definition def:fpax-boolean-valued-model (Mô hình giá trị Boole)
Một *$\mathbb{B}$-tên* là một tập các cặp $(\pi, a)$, trong đó $\pi$ là một $\mathbb{B}$-tên và $a \in \mathbb{B}$. Lớp mọi $\mathbb{B}$-tên là $\mathbf{V}^{\mathbb{B}}$. Với các $\mathbb{B}$-tên, ta định nghĩa các *giá trị* trong $\mathbb{B}$ bởi
$$ \lVert \pi \in \tau \rVert = \bigvee_{(\rho, b) \in \tau} b \wedge \lVert \pi = \rho \rVert, \qquad \lVert \sigma \subseteq \tau \rVert = \bigwedge_{(\pi, a) \in \sigma} \bigl( a \Rightarrow \lVert \pi \in \tau \rVert \bigr) , $$ {#eq:fpax-values}
và $\lVert \sigma = \tau \rVert = \lVert \sigma \subseteq \tau \rVert \wedge \lVert \tau \subseteq \sigma \rVert$. Với các ký hiệu logic, đặt $\lVert \bot \rVert = 0$, đặt $\lVert \varphi \to \psi \rVert$ là $\lVert \varphi \rVert \Rightarrow \lVert \psi \rVert$, và đặt $\lVert \forall x\, \varphi(x) \rVert$ là cận dưới lớn nhất của các $\lVert \varphi(\tau) \rVert$ với mọi $\tau \in \mathbf{V}^{\mathbb{B}}$. Lớp $\mathbf{V}^{\mathbb{B}}$ với các giá trị này là **mô hình giá trị Boole** trên $\mathbb{B}$.
:::

Các ký hiệu khác là cách viết tắt như trong Mục 12.3. Từ đó ta có $\lVert \neg \varphi \rVert = \neg \lVert \varphi \rVert$, $\lVert \varphi \wedge \psi \rVert = \lVert \varphi \rVert \wedge \lVert \psi \rVert$, một cận trên nhỏ nhất cho “hoặc”, và $\lVert \exists x\, \varphi(x) \rVert = \bigvee_\tau \lVert \varphi(\tau) \rVert$.

*Các giá trị này có được định nghĩa tốt không?* Giá trị của $\sigma = \tau$ chỉ cần các giá trị của $\pi = \rho$ với $\pi, \rho \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$. Tầng lớn hơn trong hai tầng trở nên nhỏ hơn, như trong @eq:fnam-levels, nên có thể áp dụng @thm:absm-recursion. Cận dưới lớn nhất trên mọi tên được lấy trên một lớp, nhưng các giá trị tạo thành một tập con của $\mathbb{B}$, và đây là một tập. Các quy tắc cho công thức là một phép đệ quy ở bên ngoài ZFC: mỗi công thức $\varphi$ nhận một hàm định nghĩa được của riêng nó.

::: example ex:fpax-membership (Giá trị của σ ∈ τ)
Với các tên ở trên, ta cần giá trị của hai đẳng thức. Tên rỗng không có mục nào, nên $\lVert \emptyset \subseteq \sigma \rVert = 1$, và $\lVert \sigma = \emptyset \rVert = \lVert \sigma \subseteq \emptyset \rVert = (a \Rightarrow 0) = b$. Với $\check{1}$, ta được $\lVert \sigma \subseteq \check{1} \rVert = (a \Rightarrow 1) = 1$ và $\lVert \check{1} \subseteq \sigma \rVert = (1 \Rightarrow \lVert \emptyset \in \sigma \rVert) = a$. Vậy $\lVert \sigma = \check{1} \rVert = a$. Bây giờ $\lVert \sigma \in \tau \rVert = (1 \wedge \lVert \sigma = \emptyset \rVert) \vee (b \wedge \lVert \sigma = \check{1} \rVert) = b \vee (b \wedge a) = b$. Đây là câu trả lời mà hai thế giới đã cho.
:::

Trong lý thuyết kiểu, một tên là một cây có thêm một hàm cho giá trị ở mỗi nhánh.

```lean
universe u

inductive BSet (B : Type u) : Type (u + 1)
  | mk (ι : Type u) (name : ι → BSet B) (val : ι → B)

namespace BSet

variable {B : Type u} [CompleteBooleanAlgebra B]

def eq : BSet B → BSet B → B
  | mk _ s p, mk _ t q =>
    (⨅ i, p i ⇨ ⨆ j, q j ⊓ (s i).eq (t j)) ⊓ ⨅ j, q j ⇨ ⨆ i, p i ⊓ (s i).eq (t j)

def mem (x : BSet B) : BSet B → B
  | mk _ t q => ⨆ j, q j ⊓ x.eq (t j)

end BSet
```

Nếu $B$ chỉ có hai phần tử $0$ và $1$, thì đây lại là định nghĩa của Mục 12.2. Lời giải của @exr:fpax-reflexive có một định lý đầu tiên về các đối tượng này.

## Các luật của đẳng thức

Trong Mục 12.3, các luật của đẳng thức là các quy tắc. Ở đây đẳng thức là một hàm, và ta phải chứng minh các luật của nó.

::: proposition prop:fpax-bvm-equality (Các luật của đẳng thức)
Cho $\sigma, \tau, \rho$ là các $\mathbb{B}$-tên.

1. Ta có $\lVert \sigma = \sigma \rVert = 1$, và $a \le \lVert \pi \in \sigma \rVert$ với mỗi $(\pi, a) \in \sigma$.
2. Ta có $\lVert \sigma = \tau \rVert = \lVert \tau = \sigma \rVert$.
3. Ta có $\lVert \sigma = \tau \rVert \wedge \lVert \tau = \rho \rVert \le \lVert \sigma = \rho \rVert$.
4. Ta có $\lVert \sigma = \tau \rVert \wedge \lVert \sigma \in \rho \rVert \le \lVert \tau \in \rho \rVert$.
5. Ta có $\lVert \sigma = \tau \rVert \wedge \lVert \rho \in \sigma \rVert \le \lVert \rho \in \tau \rVert$.
6. Ta có $\lVert \sigma = \tau \rVert \wedge \lVert \varphi(\sigma) \rVert \le \lVert \varphi(\tau) \rVert$ với mỗi công thức $\varphi(x)$, và trong công thức này có thể có các tên khác.
:::

::: proof
*Phần 1.* Ta dùng quy nạp theo tầng của $\sigma$. Cho $(\pi, a) \in \sigma$. Khi đó $\lVert \pi = \pi \rVert = 1$ theo giả thiết quy nạp, nên $\lVert \pi \in \sigma \rVert \ge a \wedge \lVert \pi = \pi \rVert = a$. Đây là khẳng định thứ hai. Nó cho $(a \Rightarrow \lVert \pi \in \sigma \rVert) = 1$ với mỗi mục. Vậy $\lVert \sigma \subseteq \sigma \rVert = 1$.

*Phần 2.* Định nghĩa là đối xứng.

*Phần 3.* Ta dùng quy nạp theo tầng lớn nhất trong ba tầng. Đặt $c = \lVert \sigma = \tau \rVert \wedge \lVert \tau = \rho \rVert$. Ta chỉ ra rằng $c \le \lVert \sigma \subseteq \rho \rVert$. Theo @eq:fpax-implies, ta phải chỉ ra rằng $c \wedge a \le \lVert \pi \in \rho \rVert$ với mỗi $(\pi, a) \in \sigma$. Từ $c \le \lVert \sigma \subseteq \tau \rVert$ ta được $c \wedge a \le \lVert \pi \in \tau \rVert$, và giá trị này là cận trên nhỏ nhất của các $b \wedge \lVert \pi = \upsilon \rVert$ với $(\upsilon, b) \in \tau$. Vậy chỉ cần chỉ ra rằng $c \wedge b \wedge \lVert \pi = \upsilon \rVert \le \lVert \pi \in \rho \rVert$ với mỗi $(\upsilon, b) \in \tau$. Từ $c \le \lVert \tau \subseteq \rho \rVert$ ta được $c \wedge b \le \lVert \upsilon \in \rho \rVert$. Do đó
$$ c \wedge b \wedge \lVert \pi = \upsilon \rVert \le \bigvee_{(\xi, d) \in \rho} d \wedge \lVert \pi = \upsilon \rVert \wedge \lVert \upsilon = \xi \rVert \le \bigvee_{(\xi, d) \in \rho} d \wedge \lVert \pi = \xi \rVert = \lVert \pi \in \rho \rVert . $$
Bước thứ hai là giả thiết quy nạp cho $\pi, \upsilon, \xi$. Vậy $c \le \lVert \sigma \subseteq \rho \rVert$. Nếu ta đổi chỗ $\sigma$ và $\rho$, thì $c$ giữ nguyên theo phần 2, và ta được $c \le \lVert \rho \subseteq \sigma \rVert$.

*Phần 4.* Vế trái là cận trên nhỏ nhất của các phần tử $a \wedge \lVert \tau = \sigma \rVert \wedge \lVert \sigma = \pi \rVert$ với $(\pi, a) \in \rho$. Theo phần 3, mỗi phần tử này không vượt quá $a \wedge \lVert \tau = \pi \rVert \le \lVert \tau \in \rho \rVert$.

*Phần 5.* Vế trái là cận trên nhỏ nhất của các phần tử $\lVert \sigma = \tau \rVert \wedge a \wedge \lVert \rho = \pi \rVert$ với $(\pi, a) \in \sigma$. Ở đây $\lVert \sigma = \tau \rVert \wedge a \le \lVert \pi \in \tau \rVert$ theo định nghĩa của $\lVert \sigma \subseteq \tau \rVert$. Theo phần 4, $\lVert \rho = \pi \rVert \wedge \lVert \pi \in \tau \rVert \le \lVert \rho \in \tau \rVert$.

*Phần 6.* Ta dùng quy nạp theo công thức. Đặt $e = \lVert \sigma = \tau \rVert$. Công thức $\bot$ có giá trị $0$ ở cả hai vế. Với $x \in \rho$, $\rho \in x$, $x = \rho$ và $\rho = x$, khẳng định là một trong các phần từ 2 đến 5. Trong $x \in x$ và $x = x$, ta thay lần lượt từng vị trí.

Với $\varphi \to \psi$, đặt $c = e \wedge \lVert \varphi(\sigma) \to \psi(\sigma) \rVert$. Giả thiết quy nạp cho $\varphi$, sau khi đổi chỗ $\sigma$ và $\tau$, cho $c \wedge \lVert \varphi(\tau) \rVert \le \lVert \varphi(\sigma) \rVert$. Vậy $c \wedge \lVert \varphi(\tau) \rVert \le \lVert \psi(\sigma) \rVert \wedge e \le \lVert \psi(\tau) \rVert$. Bây giờ dùng @eq:fpax-implies.

Với $\forall y\, \varphi(y, x)$, giả thiết quy nạp đúng với mỗi tên $\pi$ ở vị trí của $y$. Vậy $e \wedge \bigwedge_\pi \lVert \varphi(\pi, \sigma) \rVert$ không vượt quá mỗi $\lVert \varphi(\pi, \tau) \rVert$, và do đó không vượt quá cận dưới lớn nhất của chúng.
:::

Một lượng từ bị chặn bởi một tên chỉ cần các mục của tên đó.

::: lemma lem:fpax-bounded (Lượng từ bị chặn)
Với mỗi công thức $\varphi(x)$ và mỗi $\mathbb{B}$-tên $\sigma$,
$$ \lVert \exists x \in \sigma\ \varphi(x) \rVert = \bigvee_{(\pi, a) \in \sigma} a \wedge \lVert \varphi(\pi) \rVert, \qquad \lVert \forall x \in \sigma\ \varphi(x) \rVert = \bigwedge_{(\pi, a) \in \sigma} \bigl( a \Rightarrow \lVert \varphi(\pi) \rVert \bigr) . $$
:::

::: proof
Giá trị thứ nhất là $\bigvee_\rho \lVert \rho \in \sigma \rVert \wedge \lVert \varphi(\rho) \rVert$, lấy trên mọi tên $\rho$. Các tên $\rho = \pi$ từ các mục cho “$\ge$”, vì $a \le \lVert \pi \in \sigma \rVert$. Với “$\le$”, cho $\rho$ là một tên bất kỳ. Khi đó $\lVert \rho \in \sigma \rVert \wedge \lVert \varphi(\rho) \rVert$ là cận trên nhỏ nhất của các $a \wedge \lVert \rho = \pi \rVert \wedge \lVert \varphi(\rho) \rVert$ với $(\pi, a) \in \sigma$. Mỗi phần tử này không vượt quá $a \wedge \lVert \varphi(\pi) \rVert$, theo phần 6 của @prop:fpax-bvm-equality. Công thức thứ hai suy ra từ công thức thứ nhất cho $\neg \varphi$; xem @exr:fpax-bounded.
:::

Vậy $\lVert \sigma \subseteq \tau \rVert$ là giá trị của công thức $\forall x \in \sigma\ (x \in \tau)$, và các ký hiệu của ta phù hợp với nhau.

## Các tên của Chương 5

Một $\mathbb{P}$-tên của @def:fnam-name là một tập các cặp $(\pi, p)$ với một điều kiện $p$. Một $\mathbb{B}$-tên có một phần tử của $\mathbb{B}$ ở vị trí của $p$. Bây giờ đặt $\mathbb{B} = \operatorname{RO}(\mathbb{P})$, với ánh xạ $e: \mathbb{P} \to \mathbb{B}$ của @thm:fpos-completion. Với một $\mathbb{P}$-tên $\sigma$, đặt $\sigma^e = \{(\pi^e, e(p)) : (\pi, p) \in \sigma\}$. Theo chiều kia, một $\mathbb{B}$-tên $\sigma$ cho $\mathbb{P}$-tên $\sigma_- = \{(\pi_-, p) : (\pi, a) \in \sigma,\ e(p) \le a\}$. Một phần tử $a$ trở thành tập mọi điều kiện hứa ít nhất là $a$.

::: proposition prop:fpax-forcing-values (Forcing và các giá trị)
Cho $\mathbb{P}$ là một poset forcing, đặt $\mathbb{B} = \operatorname{RO}(\mathbb{P})$, và cho $\varphi(\sigma)$ là một công thức có một $\mathbb{P}$-tên $\sigma$ trong nó. Khi đó

1. ta có $p \Vdash^* \varphi(\sigma)$ khi và chỉ khi $e(p) \le \lVert \varphi(\sigma^e) \rVert$;
2. giá trị $\lVert \varphi(\sigma^e) \rVert$ là cận trên nhỏ nhất của mọi $e(p)$ với $p \Vdash^* \varphi(\sigma)$.
:::

Điều này cũng đúng khi trong $\varphi$ có nhiều tên. Các điều khoản của @def:fnam-star nói “trù mật dưới $p$” ở những chỗ mà các giá trị có một cận trên nhỏ nhất, và nói “với mỗi $q \le p$” ở những chỗ mà các giá trị có ký hiệu $\Rightarrow$. Phần 2 suy ra từ phần 1, vì mỗi phần tử của $\mathbb{B}$ là cận trên nhỏ nhất của các $e(p)$ nằm dưới nó. Chứng minh đầy đủ là @exr:fpax-supremum. Với các phát biểu trong $M[G]$, ta đã biết kết quả này: đó là phần 1 của @prop:fnam-boolean-rules. @fig:fpax-dictionary so sánh các từ.

::: figure fig:fpax-dictionary {fig=f9-fpax-dictionary width=0.9}
Các từ của Chương 5 và các từ của mục này. Dòng cuối không có từ tương ứng: trong mô hình giá trị Boole, không ai chọn một bộ lọc.
:::

Dòng cuối là khác biệt chính. Lớp $\mathbf{V}^{\mathbb{B}}$ không cần mô hình đếm được $M$ nào, và nó không chọn một trong hai phần tử $a$ và $\neg a$.

## Một chương trình

Trên một đại số hữu hạn, ta có thể tính mọi giá trị của các tên hữu hạn.

::: algorithm alg:fpax-values (Giá trị Boole trên một đại số hữu hạn)
Đầu vào: các $\mathbb{B}$-tên hữu hạn $\sigma$ và $\tau$ trên một đại số Boole hữu hạn. Đầu ra: các giá trị của $\sigma = \tau$ và $\sigma \in \tau$.

1. Với $\sigma \in \tau$: bắt đầu từ $v = 0$. Với mỗi $(\rho, b) \in \tau$, thay $v$ bằng $v \vee (b \wedge \lVert \sigma = \rho \rVert)$.
2. Với $\sigma \subseteq \tau$: bắt đầu từ $v = 1$. Với mỗi $(\pi, a) \in \sigma$, thay $v$ bằng $v \wedge (a \Rightarrow \lVert \pi \in \tau \rVert)$.
3. Với $\sigma = \tau$: lấy cận dưới lớn nhất của các giá trị của $\sigma \subseteq \tau$ và $\tau \subseteq \sigma$.
:::

Chương trình nằm trong `examples/F9/boolean`. Nó lưu một phần tử của đại số dưới dạng một tập các nguyên tử, trong các bit của một số. Các hàm `All` và `Some` của chương trình tính hai giá trị của @lem:fpax-bounded.

```go file=examples/F9/boolean/boolean.go region=values
// Eq gives the value of the statement s = t.
func (B Algebra) Eq(s, t Name) uint64 { return B.Sub(s, t) & B.Sub(t, s) }

// Sub gives the value of the statement that each element of s is an element of t.
func (B Algebra) Sub(s, t Name) uint64 {
    return B.All(s, func(x Name) uint64 { return B.In(x, t) })
}

// In gives the value of the statement s in t.
func (B Algebra) In(s, t Name) uint64 {
    return B.Some(t, func(x Name) uint64 { return B.Eq(s, x) })
}
```

Các phép thử kiểm tra các luật của @prop:fpax-bvm-equality. Một phép thử thứ hai lấy poset có năm điều kiện của Mục 5.9, và bổ sung đầy đủ của poset này có ba nguyên tử. Một nguyên tử nằm trong giá trị của một phát biểu khi và chỉ khi chương trình của Mục 5.9 cho kết quả là phát biểu đó đúng đối với bộ lọc generic của nguyên tử này.

::: check chk:fpax-boolean
1. Tính $\lVert \emptyset \in \sigma \rVert$ và $\lVert \tau = \check{1} \rVert$ với các tên của @ex:fpax-membership.
2. Tìm một $\mathbb{B}$-tên $\rho \ne \emptyset$ với $\lVert \rho = \emptyset \rVert = 1$.
3. Cho $\mathbb{B} = \{0, 1\}$. Các tên đại diện cho những tập nào?
4. Trong phần 3 của mệnh đề, vì sao ta quy nạp theo tầng lớn nhất chứ không theo tầng của $\sigma$?
:::
