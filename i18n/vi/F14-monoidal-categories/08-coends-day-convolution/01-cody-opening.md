---
title: Dán dọc theo một tác động
source: content/F14-monoidal-categories/08-coends-day-convolution/01-cody-opening.md
source_hash: "3d4aca78"
translator: agent
reviewed_by: ""
---

Cho $G = \{1, g\}$ là nhóm có hai phần tử. Nó tác động từ bên phải lên tập $X = \{1, 2, 3\}$, trong đó $g$ đổi chỗ $1$ với $2$ và giữ yên $3$. Nó tác động từ bên trái lên $Y = \{a, b\}$, trong đó $g$ đổi chỗ $a$ với $b$. Ta có thể nhân $X$ với $Y$ như thế nào để $G$ có thể chuyển từ nhân tử này sang nhân tử kia?

## Sáu cặp và ba lớp

Tập $X \times Y$ có sáu cặp. Ta đồng nhất
$$ (x h, y) \sim (x, h y) \qquad \text{với } h \in G . $$ {#eq:cody-gluing}
Với $h = g$, $x = 1$ và $y = b$, quy tắc này nói rằng $(2, b) \sim (1, a)$, vì $1 g = 2$ và $g b = a$. Cũng như vậy, $(2, a) \sim (1, b)$. Với $x = 3$ ta được $(3, a) \sim (3, b)$, vì $3 g = 3$. Còn lại ba lớp (@fig:cody-gluing).

::: figure fig:cody-gluing {fig=f14-cody-gluing width=0.8}
Sáu cặp $(x, y)$ của một tập ba điểm và một tập hai điểm. Mỗi đoạn thẳng nối hai cặp mà tác động của $g$ đồng nhất với nhau. Các lớp được đánh số.
:::

Tập thương là tập $X \times_G Y$ của F6 (@sec:kan-coends). Một ánh xạ từ nó tới $Z$ cũng chính là một ánh xạ $v \colon X \times Y \to Z$ với $v(xh, y) = v(x, hy)$. Với một môđun phải $M$ và một môđun trái $N$ trên một vành $R$, tích tensor $M \otimes_R N$ là nhóm abel phổ dụng với $m r \otimes n = m \otimes r n$ (@def:tnsm-tensor-product, @thm:tnsm-universal).

## Hàm tử xem như tác động

Một $G$-tập trái là một hàm tử $\mathsf{B}G \to \mathsf{Set}$, và một $G$-tập phải là một hàm tử $\mathsf{B}G^{\mathrm{op}} \to \mathsf{Set}$. Bây giờ ta thay $\mathsf{B}G$ bằng một phạm trù nhỏ $\mathcal{C}$ bất kỳ. Ta coi một hàm tử $F \colon \mathcal{C} \to \mathsf{Set}$ như một tác động. Với $f \colon c \to c'$ và $x \in F(c)$ ta viết $f x = F(f)(x) \in F(c')$. Khi đó $1 x = x$ và $(g f) x = g (f x)$. Với một tiền bó $W \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ và $w \in W(c')$ ta viết $w f = W(f)(w) \in W(c)$. Khi đó $w 1 = w$ và $w (g f) = (w g) f$. Ta dùng hai ký hiệu này trong cả chương.

Để dán $W$ với $F$, lấy tất cả các cặp $(w, x)$ với $w \in W(c)$ và $x \in F(c)$ ứng với cùng một vật $c$, rồi đồng nhất
$$ (w f, x) \sim (w, f x) \qquad \text{với } f \colon c \to c' , \; w \in W(c') , \; x \in F(c) . $$ {#eq:cody-functor-gluing}
Cặp thứ nhất nằm tại $c$ và cặp thứ hai nằm tại $c'$. Tập này là một đối mút, như trong @eq:kan-coend-formula. Những quy tắc nào giúp ta tính các tập thương như thế một cách dễ dàng? Và ta có thể dán những gì nếu $\mathcal{C}$ có một tích $\otimes$?

::: check chk:cody-opening
1. Cho $g$ giữ yên cả hai điểm của $Y = \{a, b\}$, và cho $G$ tác động lên $X = \{1, 2, 3\}$ như ở trên. $X \times Y$ có bao nhiêu lớp?
2. Cho $Y = G$ với phép nhân trái. Chứng minh rằng mỗi lớp của $X \times G$ chứa đúng một cặp $(x, 1)$.
3. @eq:cody-functor-gluing đồng nhất những phần tử nào nếu $\mathcal{C}$ chỉ có các cấu xạ đồng nhất?
:::
