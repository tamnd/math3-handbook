---
title: "Một ánh xạ biết phân thớ"
source: content/G11-characteristic-classes/01-classifying-spaces/01-clsp-opening.md
source_hash: "ece1883d"
translator: agent
reviewed_by: ""
---

Lấy dải Möbius của G4 (@ex:vbd-mobius-band) và đặt nó vào mặt phẳng theo một cách mới. Với điểm $z = (\cos t, \sin t)$ của đường tròn, gọi $L(z)$ là đường thẳng qua $0$ trong $\mathbb{R}^2$ được sinh bởi $u(t) = (\cos \tfrac{t}{2}, \sin \tfrac{t}{2})$. Góc $t + 2\pi$ cho vectơ $-u(t)$, và vectơ này sinh ra cùng một đường thẳng. Vậy $L(z)$ chỉ phụ thuộc vào $z$.

Đặt đường thẳng $L(z)$ trên điểm $z$, và xét tập

$$ E = \{ (z, v) \in S^1 \times \mathbb{R}^2 : v \in L(z) \} . $$ {#eq:clsp-mobius}

Ánh xạ $[t, s] \mapsto ((\cos t, \sin t), s \, u(t))$ là một song ánh từ dải $E_1$ của G4 lên $E$, và nó tuyến tính trên các thớ. Lớp $[t + 2\pi, -s]$ đi tới cùng một điểm, vì $-s \cdot (-u(t)) = s \, u(t)$. Đây là đẳng cấu của @prop:vbd-tautological-mobius, được đọc trên đường tròn. Vậy $E$ là một dải Möbius mà các thớ là các đường thẳng trong một mặt phẳng cố định.

## Vòng các đường thẳng

Mỗi thớ của $E$ là một điểm của đường thẳng xạ ảnh $\mathbb{R}P^1$, tức là không gian các đường thẳng qua $0$ trong $\mathbb{R}^2$. Vậy dải này cho vòng

$$ g \colon S^1 \to \mathbb{R}P^1 , \qquad z \mapsto L(z) . $$ {#eq:clsp-mobius-loop}

Khi $t$ đi từ $0$ đến $2\pi$, đường thẳng quay một góc $\pi$. Một đường thẳng quay một góc $\pi$ thì trở về vị trí ban đầu, nên vòng này đi một lần quanh $\mathbb{R}P^1$, vốn là một đường tròn. @fig:clsp-mobius ở phần mở đầu của chương vẽ dải này và đường thẳng quay.

Phân thớ tự nhiên $\gamma$ trên $\mathbb{R}P^1$ có thớ tại điểm $L$ là chính đường thẳng $L$ (@def:vbd-tautological). Tập @eq:clsp-mobius là tập các cặp $(z, v)$ với $v$ nằm trong thớ của $\gamma$ tại $g(z)$. Đó là phân thớ kéo lùi $g^* \gamma$ của @def:vbd-pullback. Ánh xạ $g$ biết phân thớ.

Mặt trụ $S^1 \times \mathbb{R}$ cũng nằm trong bức tranh này. Cố định một đường thẳng $L_0$ và đặt nó trên mỗi điểm. Tập các cặp $(z, v)$ với $v \in L_0$ là một mặt trụ, và nó là phân thớ kéo lùi của $\gamma$ theo vòng hằng tại $L_0$.

## Thêm chỗ

Một phân thớ đường cũng có thể nằm trong $S^1 \times \mathbb{R}^N$ với một $N$ lớn hơn. Khi đó vòng của nó đi vào $\mathbb{R}P^{N-1}$. Các không gian xạ ảnh tạo thành một chuỗi $\mathbb{R}P^1 \subseteq \mathbb{R}P^2 \subseteq \cdots$, và hợp của chúng là $\mathbb{R}P^\infty$. Vậy mọi vòng như thế đi vào cùng một không gian.

Thêm chỗ thì các vòng thay đổi. Trong $\mathbb{R}P^1$, một vòng có thể quay một số lần bất kỳ, và các vòng này không đồng luân với nhau. G4 chứng minh rằng trên đường tròn chỉ có hai phân thớ đường trơn, là mặt trụ và dải Möbius (@thm:vbd-line-bundles-circle). Chương này chứng tỏ rằng không gian lớn hơn quên đi vừa đủ. Trong $\mathbb{R}P^\infty$ có đúng hai lớp đồng luân của các vòng, và đó là lớp của vòng hằng và lớp của @eq:clsp-mobius-loop. Mục 1.5 chứng minh rằng các phân thớ là các lớp của ánh xạ, và Mục 1.9 chứng tỏ rằng mỗi phân thớ liên tục trên đường tròn là trơn.

Ví dụ này đặt ra các câu hỏi của chương.

1. Mỗi phân thớ trên một không gian $X$ có đến từ một ánh xạ từ $X$ vào một không gian các phẳng $k$ chiều không?
2. Một phép đồng luân của ánh xạ làm gì với phân thớ?
3. Nếu hai ánh xạ cho các phân thớ đẳng cấu, thì hai ánh xạ đó có đồng luân với nhau không?
4. Trên $S^2$ và $S^3$ có bao nhiêu phân thớ với mỗi hạng?

Trên một mặt cầu, câu trả lời cho câu hỏi cuối là một phép đếm các ánh xạ từ đường xích đạo vào một nhóm ma trận. Mục 1.6 thực hiện phép đếm này.

::: check chk:clsp-opening

1. Gọi $L'(z)$ là đường thẳng được sinh bởi chính $z = (\cos t, \sin t)$. Tập các cặp $(z, v)$ với $v \in L'(z)$ là phân thớ nào trên $S^1$? Vòng của nó quay quanh $\mathbb{R}P^1$ bao nhiêu lần?
2. Vì sao chính vectơ $u(t)$ không cho một ánh xạ từ $S^1$ vào $\mathbb{R}^2$?
3. Hãy cho một lát cắt không triệt tiêu của mặt trụ, và giải thích vì sao dải @eq:clsp-mobius không có lát cắt nào như vậy.
:::
