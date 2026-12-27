---
title: "Số chiều −1 và số chiều 1/2"
source: content/F14-monoidal-categories/12-deligne-theorem/01-dlgn-opening.md
source_hash: "c1f3bee7"
translator: agent
reviewed_by: ""
---

Một không gian vectơ có số chiều $d$ có bình phương đối xứng với số chiều $\frac{1}{2} d(d + 1)$ và bình phương ngoài với số chiều $\frac{1}{2} d(d - 1)$. Các công thức này nói gì khi $d = -1$? Chúng cho ta $0$ và $1$. Có vật nào hành xử như vậy không?

Có, và vật ấy nằm trong Chương 11. Cho $K$ là một trường có đặc số 0, và $L$ là đường thẳng lẻ của $\mathsf{sVect}_K$ (@ex:tnag-super-line). [[categorical-dimension|Số chiều]] của một siêu không gian có $p$ vectơ cơ sở chẵn và $q$ vectơ cơ sở lẻ là $p - q$ (@eq:rgpv-super), nên $\dim L = -1$. Phép đối xứng của $L \otimes L$ là $-1$. Vậy bình phương đối xứng của $L$, tức là phần mà trên đó phép đối xứng bằng $1$, là $0$. Bình phương ngoài là toàn bộ $L \otimes L$, và đây là một đường thẳng bậc chẵn. Số chiều của nó là $1$.

Vậy các công thức cho lũy thừa đối xứng và lũy thừa ngoài cũng đúng với $d = -1$. Số chiều không đếm các vectơ cơ sở. Số chiều là một vô hướng cho biết các nhóm đối xứng tác động như thế nào.

## Biểu diễn hoán vị của nửa điểm

Bây giờ lấy $d = \frac{1}{2}$. Không có siêu không gian nào có số chiều này. Có phạm trù đối xứng nào có một vật như thế không?

Cho $S_n$ tác động lên $X = K^n$ bằng cách hoán vị cơ sở $v_1, \dots, v_n$. Ta có các ánh xạ sau giữa các biểu diễn:
$$ u \colon K \to X , \quad 1 \mapsto \sum_i v_i , \qquad c \colon X \to K , \quad v_i \mapsto 1 , \qquad m \colon X \otimes X \to X , \quad v_i \otimes v_j \mapsto \delta_{ij} v_i . $$
Ta hợp thành chúng và xem số $n$ xuất hiện ở đâu. Hợp thành $c \circ u$ là $n$. Gọi $m^* \colon X \to X \otimes X$ là ánh xạ $v_i \mapsto v_i \otimes v_i$. Khi đó $m \circ m^* = 1$ và $c \circ m \circ m^* \circ u = n$. Vậy $n$ đi vào các quy tắc chỉ với tư cách là giá trị của một mảnh kín. Mọi hệ số khác đều là 0 hoặc 1. Trong các quy tắc này ta có thể viết một vô hướng $t \in K$ thay cho $n$, và không có gì buộc $t$ phải là một số tự nhiên.

Từ nhận xét này, Deligne dựng nên các phạm trù. Với mỗi $t \in K$ có một phạm trù như thế, với một vật $X$ có số chiều $t$. Các phạm trù này là chủ đề của @sec:dlgn-partitions. Với $t = \frac{1}{2}$, các lũy thừa ngoài của $X$ có số chiều lần lượt là
$$ t = \tfrac{1}{2} , \qquad \tfrac{1}{2} t(t - 1) = -\tfrac{1}{8} , \qquad \tfrac{1}{6} t(t - 1)(t - 2) = \tfrac{1}{16} , \qquad \dots $$ {#eq:dlgn-half-powers}
Không có số nào trong các số này bằng $0$, vì $t - k \neq 0$ với mỗi số nguyên $k$. Với đường thẳng lẻ, không có lũy thừa ngoài nào bằng $0$, nhưng bình phương đối xứng thì bằng $0$. Với $t = \frac{1}{2}$, cũng không có lũy thừa đối xứng nào bằng $0$.

## Câu hỏi của chương

Theo @thm:tnag-exterior, một phạm trù trong đặc số 0 gần với các biểu diễn của một nhóm nếu với mỗi vật, có một lũy thừa ngoài nào đó bằng $0$. Đường thẳng lẻ không qua được phép thử này, mà phạm trù của nó vẫn dễ mô tả. Vật với $t = \frac{1}{2}$ cũng không qua được, và ta sẽ thấy rằng phạm trù của vật này không có hàm tử nào đến các siêu không gian. Điều gì phân biệt hai trường hợp ấy?

Lũy thừa ngoài và lũy thừa đối xứng là hai trường hợp đơn giản nhất của một họ các phép dựng, đó là các hàm tử Schur. Mỗi biểu đồ Young ứng với một hàm tử Schur. Câu trả lời của Deligne là: phạm trù đến từ một siêu nhóm khi và chỉ khi với mỗi vật có ít nhất một hàm tử Schur cho ta $0$.

Trong chương này $K$ là một trường. Ta viết $t = \dim X$ cho số chiều của một vật, và viết $S_n$ cho nhóm đối xứng với tích $vw$, trong đó $w$ thực hiện trước rồi đến $v$.

::: check chk:dlgn-opening
1. Một vật có số chiều $-2$. Bình phương đối xứng và bình phương ngoài của nó có số chiều bao nhiêu? Hãy nêu một siêu không gian có các số ấy.
2. Với những $k$ nào thì lũy thừa ngoài thứ $k$ của $K^3$ bằng $0$? Với những $k$ nào thì $\frac{1}{k!} t(t - 1) \cdots (t - k + 1) = 0$ nếu $t = 3$?
3. Tính $(1_X \otimes c) \circ m^*$ và $m \circ (u \otimes 1_X)$.
:::
