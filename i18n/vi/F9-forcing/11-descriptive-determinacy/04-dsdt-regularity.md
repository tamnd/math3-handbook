---
title: "Phạm trù và độ đo"
source: content/F9-forcing/11-descriptive-determinacy/04-dsdt-regularity.md
source_hash: "b937160e"
translator: agent
reviewed_by: ""
---

Một tập số thực có thể nhỏ theo hai cách: tập đó có thể là gầy (@def:baire-meagre), hoặc có thể có độ đo không (@def:leb-measure-zero). Không tính chất nào suy ra tính chất kia. Trong mục này, cùng một chứng minh cho thấy các tập giải tích có tính chất tốt đối với cả hai khái niệm. Chứng minh đó dùng tiên đề chọn.

## Các tập tốt, nếu bỏ qua một sai số nhỏ

::: definition def:dsdt-baire-property (Tính chất Baire)
Một tập $A \subseteq X$ có **tính chất Baire** nếu có một tập mở $O$ sao cho hiệu đối xứng $A \mathbin{\triangle} O$ là gầy.
:::

Mỗi tập Borel đều có tính chất này. Một tập mở có tính chất này. Nếu $A \mathbin{\triangle} O$ là gầy, thì phần bù của $A$ sai khác tập mở $X \setminus \overline{O}$ một tập con của $(A \mathbin{\triangle} O) \cup (\overline{O} \setminus O)$, và biên $\overline{O} \setminus O$ của một tập mở là không đâu trù mật. Với một hợp đếm được, ta lấy hợp của các tập mở.

Với độ đo, ta cần một kết quả thuộc về lý thuyết độ đo. Cuốn N6 xây dựng các độ đo. Ở đây ta lấy kết quả đó từ tài liệu tham khảo [@oxtoby1980; @kechris1995, Section 17].

> *Độ đo tung đồng xu.* Có đúng một hàm cộng tính đếm được $\mu$ trên các tập Borel của $\mathcal{C}$ sao cho $\mu([s]) = 2^{-\operatorname{len}(s)}$ với mỗi dãy bit hữu hạn $s$. Cộng tính đếm được có nghĩa là: $\mu(\bigcup_i B_i) = \sum_i \mu(B_i)$ với các tập $B_0, B_1, \dots$ đôi một rời nhau. Với mỗi tập Borel $B$ và mỗi $\varepsilon > 0$ có một tập mở $O \supseteq B$ sao cho $\mu(O) < \mu(B) + \varepsilon$.

Vậy $\mu([s])$ là xác suất để một đồng xu cân đối cho ra các bit của $s$. Một tập $A \subseteq \mathcal{C}$ là *tập có độ đo không* nếu nó nằm trong những tập Borel có độ đo nhỏ tùy ý. Khi đó $A$ nằm trong một tập Borel có độ đo $0$. Một tập $A \subseteq \mathcal{C}$ là *đo được* nếu $A \mathbin{\triangle} B$ là tập có độ đo không với một tập Borel $B$ nào đó, và khi đó $\mu(A) = \mu(B)$.

Khái niệm này trùng với tính đo được Lebesgue trên $[0, 1]$. Các chữ số nhị phân cho một ánh xạ từ $\mathcal{C}$ lên $[0, 1]$, và $[s]$ được ánh xạ lên một khoảng có độ dài $2^{-\operatorname{len}(s)}$. Chỉ có đếm được điểm có hai nghịch ảnh. Và một tập là đo được Lebesgue khi và chỉ khi hiệu đối xứng của nó với một tập Borel nào đó có độ đo không [@oxtoby1980].

## Một chứng minh cho cả hai

Cho $\mathcal{I}$ là một họ các tập con của $X$. Họ này là một *σ-ideal* nếu nó chứa mỗi tập con của các phần tử của nó và mỗi hợp đếm được các phần tử của nó. Ta xét một σ-ideal có thêm hai tính chất:

1. mỗi phần tử của $\mathcal{I}$ nằm trong một tập Borel thuộc $\mathcal{I}$;
2. mỗi họ các tập Borel đôi một rời nhau và không thuộc $\mathcal{I}$ là đếm được.

Một tập là *$\mathcal{I}$-đo được* nếu hiệu đối xứng của nó với một tập Borel nào đó thuộc $\mathcal{I}$.

::: lemma lem:dsdt-two-ideals (Hai trường hợp)
Các tập con gầy của $X$ tạo thành một σ-ideal có các tính chất 1 và 2, và các tập con của $\mathcal{C}$ có độ đo không cũng vậy. Với các tập gầy, “$\mathcal{I}$-đo được” có nghĩa là “có tính chất Baire”.
:::

::: proof
*Tập gầy.* Một tập gầy nằm trong một hợp đếm được các tập đóng không đâu trù mật. Điều này cho tính chất 1. Với tính chất 2, cho $(B_i)_{i \in I}$ là các tập Borel đôi một rời nhau và không gầy. Chọn các tập mở $O_i$ sao cho $B_i \mathbin{\triangle} O_i$ là gầy. Khi đó $O_i \ne \emptyset$. Với $i \ne j$, tập mở $O_i \cap O_j$ là gầy, vì $B_i \cap B_j = \emptyset$. Vậy tập này rỗng theo định lý phạm trù Baire (@thm:baire-category). Mỗi tập $O_i$ có một tập cơ sở $[s]$ nằm trong nó, và chỉ có đếm được tập cơ sở. Vậy $I$ đếm được. Khẳng định cuối đúng vì mỗi tập Borel có tính chất Baire.

*Tập có độ đo không.* Tính chất 1 là một phần của định nghĩa. Cho $(B_i)_{i \in I}$ là các tập Borel đôi một rời nhau và có độ đo dương. Với mỗi $n \ge 1$, nhiều nhất $n$ tập trong số đó có độ đo ít nhất là $1/n$, vì tổng không vượt quá $1$. Vậy $I$ đếm được.
:::

::: lemma lem:dsdt-envelope (Bao)
Cho $\mathcal{I}$ là một σ-ideal trên $X$ có các tính chất 1 và 2. Với mỗi tập $A \subseteq X$ có một tập Borel $\hat{A} \supseteq A$ sao cho $\hat{A} \setminus B \in \mathcal{I}$ với mỗi tập Borel $B \supseteq A$.
:::

::: proof
Theo bổ đề Zorn, có một họ tối đại gồm các tập Borel đôi một rời nhau, không thuộc $\mathcal{I}$ và không giao với $A$. Họ này đếm được theo tính chất 2. Cho $\hat{A}$ là phần bù của hợp của họ này. Đây là một tập Borel nhận $A$ làm tập con. Cho $B \supseteq A$ là một tập Borel. Tập $\hat{A} \setminus B$ là tập Borel, không giao với $A$ và rời với mọi phần tử của họ. Nếu tập này không thuộc $\mathcal{I}$, thì ta có thể thêm nó vào họ.
:::

::: theorem thm:dsdt-baire-property (Các tập giải tích có các tính chất chính quy)
Cho $\mathcal{I}$ là một σ-ideal trên $\mathcal{N}$ hoặc $\mathcal{C}$ có các tính chất 1 và 2. Khi đó mỗi tập giải tích là $\mathcal{I}$-đo được. Nói riêng, mỗi tập số thực giải tích và mỗi tập số thực đối giải tích có tính chất Baire, và mỗi tập con giải tích cũng như mỗi tập con đối giải tích của $\mathcal{C}$ là đo được.
:::

::: proof
Cho $A$ là tập giải tích, với một cây $T$ như trong @lem:dsdt-tree-form. Với $t \in \omega^{<\omega}$, đặt
$$ A_t = \{x : (x, y) \in [T] \text{ với ít nhất một } y \supseteq t\} , \qquad C_t = \{x : (x \restriction \operatorname{len}(t), t) \in T\} . $$ {#eq:dsdt-pieces}
Khi đó $A_\emptyset = A$ và $A_t \subseteq C_t$. Tập $C_t$ vừa đóng vừa mở, vì chỉ có hữu hạn số hạng của $x$ có vai trò. Đặt $B_t = \hat{A_t} \cap C_t$ với bao lấy từ @lem:dsdt-envelope. Vậy $B_t$ là một tập Borel với $A_t \subseteq B_t \subseteq C_t$.

*Các sai số.* Ta có $A_t = \bigcup_n A_{t^\frown n} \subseteq \bigcup_n B_{t^\frown n}$, và tập cuối cùng là tập Borel. Vậy theo tính chất của bao, tập
$$ N_t = B_t \setminus \bigcup_{n \in \omega} B_{t^\frown n} $$ {#eq:dsdt-errors}
thuộc $\mathcal{I}$. Chỉ có đếm được $t$, nên $N = \bigcup_t N_t$ thuộc $\mathcal{I}$.

*Không có sai số nào khác.* Ta khẳng định rằng $B_\emptyset \setminus N \subseteq A$. Cho $x \in B_\emptyset \setminus N$. Vì $x \notin N_\emptyset$, có một $y_0$ với $x \in B_{(y_0)}$. Vì $x \notin N_{(y_0)}$, có một $y_1$ với $x \in B_{(y_0, y_1)}$, và cứ thế tiếp tục. Như vậy ta được một $y \in \mathcal{N}$ với $x \in B_{y \restriction n} \subseteq C_{y \restriction n}$ với mọi $n$. Vậy $(x \restriction n, y \restriction n) \in T$ với mọi $n$, và $x \in A$.

Vậy $B_\emptyset \setminus N \subseteq A \subseteq B_\emptyset$, nên hiệu đối xứng của $A$ với tập Borel $B_\emptyset$ thuộc $\mathcal{I}$. Với các tập đối giải tích, ta lấy phần bù.
:::

Ta đi theo cây và bỏ qua một sai số nhỏ ở mỗi đỉnh, và chỉ có đếm được đỉnh. Ta cần các bao vì lúc đầu ta chưa biết rằng các mẩu $A_t$ là đo được.

::: example ex:dsdt-flips (Một cách thử cho các tập nhỏ)
Một tập $A \subseteq \mathcal{C}$ là *bất biến dưới các thay đổi hữu hạn* nếu $x \in A$ kéo theo $x' \in A$ mỗi khi $x'$ chỉ khác $x$ ở hữu hạn vị trí. Tập $P$ các dãy có vô hạn bit $1$ là một ví dụ.

Cho một tập $A$ như vậy có tính chất Baire. Khi đó $A$ là gầy hoặc phần bù của $A$ là gầy. Nếu $A$ không gầy, thì $A \mathbin{\triangle} O$ là gầy với một tập mở $O \ne \emptyset$. Vậy với một $s$ nào đó, tập $[s] \setminus A$ là gầy. Với mỗi $t$ có cùng độ dài với $s$, phép thay các bit đầu tiên ánh xạ $[s]$ lên $[t]$, bảo toàn các tập gầy, và ánh xạ $[s] \setminus A$ lên $[t] \setminus A$. Vậy $\mathcal{C} \setminus A$ là một hợp hữu hạn các tập gầy.

Vậy với một tập giải tích có tính bất biến này thì không có trường hợp ở giữa. Với độ đo có một luật tương tự: $\mu(A)$ bằng $0$ hoặc $1$.
:::

Kết quả này đi được bao xa? Chứng minh cần một cây trên $\omega$. Một tập $\boldsymbol{\Sigma}^1_2$ có một cây tương tự, nhưng là cây trên một số thứ tự không đếm được (Mục 11.5), và một hợp của $\aleph_1$ tập nhỏ không nhất thiết là nhỏ. Mục 11.6 chỉ ra rằng đây không phải là một điểm yếu của chứng minh: ZFC không thể chứng minh định lý này cho tầng tiếp theo, nếu ZFC phi mâu thuẫn.

::: check chk:dsdt-regularity
1. Tập mở $O$ nào chỉ ra rằng tập $P$ trong @ex:dsdt-infinitely-many có tính chất Baire?
2. Cho $\mathcal{I}$ là họ các tập con đếm được của $\mathcal{C}$. Tính chất nào trong hai tính chất 1 và 2 không đúng?
3. Cho $\hat{A}$ và $A^*$ là hai bao của $A$. Chỉ ra rằng $\hat{A} \mathbin{\triangle} A^* \in \mathcal{I}$.
4. Chứng minh của @thm:dsdt-baire-property dùng ở đâu việc $T$ là một cây trên $\omega \times \omega$, chứ không phải trên $\omega \times \omega_1$?
:::
