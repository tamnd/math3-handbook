---
title: Bài tập
source: content/F14-monoidal-categories/02-coherence/exercises.md
source_hash: "027dbaae"
translator: agent
reviewed_by: ""
---

::: exercise exr:mlch-words {level=1}
Tìm dãy chữ và dạng chuẩn của ba từ sau trên $\{a, b, c\}$:
$$ ((a \otimes I) \otimes b) \otimes (I \otimes (c \otimes b)) , \qquad (a \otimes (I \otimes I)) \otimes a , \qquad I \otimes (I \otimes I) . $$
Giữa những từ nào trong số đó có một cấu xạ hình thức?
:::

::: exercise exr:mlch-which-formal {level=1}
Mỗi phần cho hai cấu xạ có cùng nguồn và đích trong một phạm trù monoidal. Chúng có phải là giá trị của hai cấu xạ hình thức $v \to w$ không? Chúng có bằng nhau không?

1. $\lambda_{I \otimes A}$ và $1_I \otimes \lambda_A$, từ $I \otimes (I \otimes A)$ tới $I \otimes A$.
2. Ánh xạ $x \otimes y \mapsto y \otimes x$ và ánh xạ đồng nhất của $V \otimes V$, với không gian $V = K^2$.
3. $\alpha_{B, C, D} \circ ((f \otimes 1_C) \otimes 1_D)$ và $(f \otimes (1_C \otimes 1_D)) \circ \alpha_{A, C, D}$, với một cấu xạ $f \colon A \to B$.
4. $\alpha_{T, T, T}$ và $\alpha_{T, T, T} \circ \alpha_{T, T, T}$, với một vật có $(T \otimes T) \otimes T = T \otimes (T \otimes T)$.
:::

::: exercise exr:mlch-four {level=1}
Viết năm cách đặt dấu ngoặc cho bốn nhân tử $a$, $b$, $c$, $d$ và năm bước giữa chúng. Tính độ đo $m$ của @prop:mlch-routes cho mỗi từ. Có bao nhiêu đường đi bắt đầu ở từ thứ nhất và kết thúc ở từ cuối cùng, và chúng dài bao nhiêu?
:::

::: exercise exr:mlch-strict-pentagon {level=1}
1. Cho $\mathcal{D}$ là một phạm trù monoidal ngặt. Ngũ giác và tam giác nói gì?
2. Cho $M$ là một vị nhóm giao hoán. Nó cho một phạm trù monoidal ngặt có một vật $\ast$: các cấu xạ là các phần tử của $M$, và cả $\circ$ lẫn $\otimes$ đều là tích của $M$. Bây giờ thay phép kết hợp bằng một phần tử khả nghịch $a \in M$, và thay $\lambda$ và $\rho$ bằng các phần tử khả nghịch $l$ và $r$. Với những $a$, $l$ và $r$ nào ta vẫn có một phạm trù monoidal?
:::

::: exercise exr:mlch-group-cayley {level=2}
Cho $G$ là một nhóm, xem như một phạm trù monoidal có các phần tử làm vật và chỉ có các cấu xạ đồng nhất.

1. Mô tả các vật và các cấu xạ của $\mathcal{E}(G)$.
2. @thm:mlch-strictification cho ta điều gì với $G$?
3. Suy ra định lý Cayley: $G$ đẳng cấu với một nhóm các hoán vị của tập hợp $G$. Bạn dùng các phần tử nghịch đảo ở đâu?
:::

::: exercise exr:mlch-loops {level=2}
1. Cho $f \colon v \to v$ là một cấu xạ hình thức. Chứng minh rằng $f(X)$ là ánh xạ đồng nhất của $v(X)$ trong mỗi phạm trù monoidal.
2. Cho $K$ có nhiều hơn hai phần tử, và cho $c \in K$ với $c \neq 0, 1$. Phép nhân với $c$ là một đẳng cấu $V \otimes V \to V \otimes V$ tự nhiên theo $V$. Chứng minh rằng nó không phải là giá trị của một cấu xạ hình thức $a \otimes a \to a \otimes a$ nếu $V \neq 0$.
3. Tìm hai đẳng cấu tự nhiên khác nhau $(V \otimes W) \otimes V \to V \otimes (W \otimes V)$ của các $K$-không gian, cho bởi các công thức không có vô hướng. Đẳng cấu nào là hình thức?
:::

::: exercise exr:mlch-free-monoid {level=2}
Cho $S^*$ là vị nhóm tự do trên $S$, tức tập hợp các dãy hữu hạn các chữ. Ta xem nó như một phạm trù monoidal chỉ có các cấu xạ đồng nhất.

1. Chứng minh rằng $v \mapsto \bar v$ là một hàm tử monoidal ngặt $\mathcal{F}(S) \to S^*$, và rằng nó là một tương đương.
2. Hàm tử $r \colon S^* \to \mathcal{F}(S)$ gửi $p$ tới dạng chuẩn của nó. Tìm một cấu trúc làm cho nó là monoidal mạnh. Nó có ngặt không?
3. Chứng minh rằng khẳng định trong phần 1 kéo theo @thm:mlch-coherence.
:::

::: exercise exr:mlch-invertible {level=2}
Cho $G$ là một nhóm và $\omega$ là một 3-đối chu trình chuẩn hóa của $G$ với giá trị trong $K^\times$.

1. Gọi một vật $A$ của một phạm trù monoidal là khả nghịch nếu có một vật $B$ với $A \otimes B \cong I \cong B \otimes A$. Chứng minh rằng các vật khả nghịch của một phạm trù monoidal vừa ngặt vừa là phạm trù khung lập thành một nhóm với phép $\otimes$.
2. Cho $\mathsf{Vect}_K(G, \omega)$ tương đương monoidal với một phạm trù vừa ngặt vừa là phạm trù khung. Chứng minh rằng $\omega$ là một đối bờ.
3. Cho $\omega = 1$. Tìm một phạm trù monoidal vừa ngặt vừa là phạm trù khung, tương đương monoidal với phạm trù các không gian phân bậc $V$ có $V \cong K_a$ với một $a \in G$ nào đó.
:::

::: exercise exr:mlch-left-module {level=3}
Một tự hàm tử môđun trái của $\mathcal{C}$ có các đẳng cấu tự nhiên $\gamma_{X, Y} \colon X \otimes F(Y) \to F(X \otimes Y)$.

1. Cho $M$ là một vị nhóm. Tìm mọi ánh xạ $f \colon M \to M$ có $f(xy) = x f(y)$, và hợp thành của chúng.
2. Cho $\mathcal{C}^{\mathrm{rev}}$ là phạm trù $\mathcal{C}$ với tích $A \otimes^{\mathrm{rev}} B = B \otimes A$. Tìm $\alpha$, $\lambda$ và $\rho$ cho nó từ các ánh xạ đó của $\mathcal{C}$.
3. Viết hai quy tắc mà $\gamma$ phải thỏa mãn. Chứng minh rằng $- \otimes A$ là một tự hàm tử môđun trái.
4. Phạm trù các tự hàm tử môđun trái với phép hợp thành tương đương với phạm trù monoidal nào?
:::

::: exercise exr:mlch-degree {level=2}
Xét đồ thị của mọi cách đặt dấu ngoặc cho $n \ge 3$ nhân tử.

1. Chứng minh rằng có đúng $n - 2$ cạnh gặp nhau tại mỗi đỉnh.
2. Suy ra số cạnh từ số đỉnh với $n = 5, 6, 7$.
:::

::: exercise exr:mlch-count {level=2 compute=true}
Dùng `LeftBrackets`, `Graph` và `Count` của gói `coherence`. Với $n = 3, 4, 5, 6, 7$, tìm số cách đặt dấu ngoặc và số bước giữa chúng. Sau đó đếm các đường đi từ cách đặt mọi dấu ngoặc ở bên trái tới cách đặt mọi dấu ngoặc ở bên phải, và tìm độ dài của đường đi ngắn nhất và của đường đi dài nhất. So sánh với @prop:mlch-routes và @exr:mlch-degree.
:::

::: exercise exr:mlch-lean {level=2 lean=true}
Chứng minh đẳng thức của @ex:mlch-one-line trong Lean hai lần, một lần bằng chiến thuật `monoidal` và một lần bằng tay. Trong Mathlib, `f ▷ X` là $f \otimes 1_X$ và `X ◁ f` là $1_X \otimes f$, còn `f ≫ g` là `f` trước rồi `g` sau.

```lean
import Mathlib.Tactic.CategoryTheory.Monoidal.Basic
open CategoryTheory MonoidalCategory

example {V : Type*} [Category V] [MonoidalCategory V] (A B C : V) :
    (ρ_ A).hom ▷ B ▷ C ≫ (α_ A B C).hom =
      (α_ A (𝟙_ V) B).hom ▷ C ≫ (α_ A (𝟙_ V ⊗ B) C).hom ≫
        A ◁ (α_ (𝟙_ V) B C).hom ≫ A ◁ (λ_ (B ⊗ C)).hom := by
  sorry
```
:::

::: exercise exr:mlch-termination {level=3}
Ta cho phép các vật đơn vị trong các từ. Một bước thay một phần $(x \otimes y) \otimes z$ của một từ bằng $x \otimes (y \otimes z)$, hoặc một phần $I \otimes x$ bằng $x$, hoặc một phần $x \otimes I$ bằng $x$. Ở đây $x$, $y$ và $z$ là các từ bất kỳ.

1. Mở rộng độ đo $m$ của @prop:mlch-routes cho các từ có vật đơn vị, và chứng minh rằng mỗi bước làm nó giảm.
2. Chứng minh rằng một từ mà không có bước nào bắt đầu ở đó là một dạng chuẩn.
3. Cho $v$ là một từ. Chứng minh rằng mỗi dãy bước đi từ $v$ kết thúc ở $r(\bar v)$ sau hữu hạn bước, dù ta làm các bước theo thứ tự nào.
:::

::: exercise exr:mlch-composite-functor {level=3}
Cho $F \colon \mathcal{C} \to \mathcal{D}$ và $F' \colon \mathcal{D} \to \mathcal{D}_1$ là các hàm tử monoidal mạnh, và cho $G_F$, $G_{F'}$ và $G_{F' \circ F}$ là các hàm tử ngặt của chứng minh của @prop:mlch-strict-functor. Chứng minh rằng $G_{F' \circ F} = G_{F'} \circ G_F$.
:::

::: exercise exr:mlch-direct {level=4 source=maclane1963natural}
Chứng minh @thm:mlch-coherence cho mọi từ, kể cả các từ có vật đơn vị, từ ngũ giác, tam giác và @thm:mnct-kelly, và không dùng phạm trù ngặt. Dùng các bước của @exr:mlch-termination và dạng của chứng minh bằng cách viết lại trong @sec:mlch-rewriting.
:::

## Cùng trao đổi

- *Hãy dạy lại.* Giải thích cho một người bạn sự khác nhau giữa "mọi biểu đồ của các phép kết hợp đều giao hoán" và "mọi biểu đồ hình thức đều giao hoán". Dùng một vật $T$ và dấu $-1$.
- Một số cuốn sách nói "theo định lý Mac Lane, ta có thể giả sử $\mathcal{C}$ là ngặt". Tìm một phát biểu về các phạm trù monoidal mà với nó câu này là một bước đầu đúng của chứng minh, và một phát biểu mà với nó câu này không phải là một bước đầu đúng.
- Dự án: mở rộng gói `coherence` cho các từ có vật đơn vị, với các bước của @exr:mlch-termination. Vẽ đồ thị của mọi từ mà bạn có thể tới được từ $((I \otimes a) \otimes (b \otimes I)) \otimes c$.
