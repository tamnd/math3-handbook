---
title: "Entropy như một hàm của tập hợp"
source: content/P5-information-theory/03-entropy-inequalities/02-shea-submodular.md
source_hash: "4310a0ad"
translator: agent
reviewed_by: ""
---

Cho $X_1, \ldots, X_n$ là các biến ngẫu nhiên nhận giá trị trong các bảng chữ cái hữu hạn. Ta viết $[n] = \{1, \ldots, n\}$. Với một tập $S \subseteq [n]$, gọi $X_S$ là danh sách các biến $X_i$ với $i \in S$, theo thứ tự tăng của chỉ số. Vậy $X_{\{1, 3\}} = (X_1, X_3)$ và $X_{[n]} = X^n$. Với tập rỗng, $X_\emptyset$ là một hằng số: nó chỉ có một giá trị, là danh sách rỗng.

Bây giờ mỗi tập $S$ có một số $H(X_S)$. Với $n$ biến, ta có $2^n$ số như vậy, và chương này hỏi có những hệ thức nào giữa chúng.

::: example ex:shea-table (Ba bit)
Cho $(X_1, X_2, X_3)$ là một trong bốn từ $000$, $001$, $011$ và $111$, mỗi từ với xác suất $\frac14$. Khi đó $X_2$ là một bit cân đối. Các bit $X_1$ và $X_3$ nhận giá trị 1 với các xác suất $\frac14$ và $\frac34$. Mỗi cặp có ba giá trị, với các xác suất $\frac12, \frac14, \frac14$ theo một thứ tự nào đó. Vậy các entropy là

| $S$ | $\emptyset$ | $\{1\}$ | $\{2\}$ | $\{3\}$ | $\{1, 2\}$ | $\{1, 3\}$ | $\{2, 3\}$ | $\{1, 2, 3\}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $H(X_S)$ | 0 | 0.811 | 1 | 0.811 | 1.5 | 1.5 | 1.5 | 2 |

Tập lớn hơn có entropy lớn hơn. Ngoài ra, hai cặp $\{1, 2\}$ và $\{1, 3\}$ có tổng entropy là $1.5 + 1.5 = 3$. Hợp và giao của chúng có tổng entropy là $2 + 0.811 = 2.811$, nhỏ hơn số trên.
:::

Điều ghi ở dòng cuối của ví dụ là một quy luật chung.

::: theorem thm:shea-submodular (Tính dưới môđun của entropy) {lean="none: chưa có trong Mathlib"}
Cho $X_1, \ldots, X_n$ nhận giá trị trong các bảng chữ cái hữu hạn, và cho $S, T \subseteq [n]$.

1. Ta có $H(X_\emptyset) = 0$, và $H(X_S) \le H(X_T)$ nếu $S \subseteq T$.
2. Ta có $H(X_S) + H(X_T) \ge H(X_{S \cup T}) + H(X_{S \cap T})$.
3. Vế trái của phần 2 trừ đi vế phải bằng $H(X_{S \setminus T} \mid X_{S \cap T}) - H(X_{S \setminus T} \mid X_T)$.
:::

Phần 2 là **tính dưới môđun của entropy**. @fig:shea-lattice minh họa tính chất này cho bảng ở trên.

::: proof
*Phần 1.* Một hằng số có entropy bằng 0. Nếu $S \subseteq T$, thì $X_S$ là một hàm của $X_T$, và @prop:entr-functions cho $H(X_S) \le H(X_T)$.

*Phần 3.* Danh sách $X_S$ và cặp $(X_{S \cap T}, X_{S \setminus T})$ xác định lẫn nhau, nên chúng có cùng entropy. Điều tương tự đúng với $X_{S \cup T}$ và cặp $(X_T, X_{S \setminus T})$. Quy tắc dây chuyền (@thm:entr-chain-rule) cho
$$ H(X_S) = H(X_{S \cap T}) + H(X_{S \setminus T} \mid X_{S \cap T}) , \qquad H(X_{S \cup T}) = H(X_T) + H(X_{S \setminus T} \mid X_T) . $$
Lấy đẳng thức thứ nhất trừ đẳng thức thứ hai, rồi chuyển $H(X_T)$ và $H(X_{S \cap T})$ sang vế kia.

*Phần 2.* Tập $S \cap T$ là tập con của $T$, nên $X_T$ là cặp $(X_{S \cap T}, X_{T \setminus S})$. Theo phần 2 của @thm:entr-conditioning, điều kiện dài hơn cho entropy nhỏ hơn hoặc bằng. Vậy hiệu trong phần 3 ít nhất là 0.
:::

::: figure fig:shea-lattice {fig=p5-shea-lattice width=0.8}
Các tập $S = \{1, 2\}$ và $T = \{1, 3\}$ cùng với hợp và giao của chúng, và các entropy của @ex:shea-table. Hai tập ở hàng giữa có tổng là 3. Tập ở trên cùng và tập ở dưới cùng có tổng là 2.811.
:::

Ba trường hợp cho thấy định lý chứa những gì.

- Nếu $S \subseteq T$, thì $S \setminus T$ là tập rỗng. Cả hai số hạng trong phần 3 là entropy của một hằng số, và phần 2 là đẳng thức $H(X_S) + H(X_T) = H(X_T) + H(X_S)$. Trường hợp $S = T$ thuộc loại này.
- Nếu $S \cap T = \emptyset$, thì điều kiện $X_{S \cap T}$ là một hằng số và không thay đổi gì. Phần 2 là tính cộng tính dưới, $H(X_S) + H(X_T) \ge H(X_S, X_T)$.
- Nếu $S = K \cup \{i\}$ và $T = K \cup \{j\}$, với $i \ne j$ nằm ngoài $K$, thì hiệu trong phần 3 là $H(X_i \mid X_K) - H(X_i \mid X_K, X_j)$. Biến mới $X_i$ thêm vào một tập không nhiều entropy hơn so với khi thêm vào một phần của tập đó.

Hiệu trong phần 3 có một tên gọi trong Mục 2.3. Đó là thông tin có điều kiện $I(X_{S \setminus T}; X_{T \setminus S} \mid X_{S \cap T})$, theo @eq:mutu-conditional-forms. Vậy dấu bằng trong phần 2 xảy ra khi và chỉ khi $X_{S \setminus T}$ và $X_{T \setminus S}$ độc lập khi biết mỗi giá trị của $X_{S \cap T}$ có xác suất dương. Trong @ex:shea-table, các cặp $\{1, 2\}$ và $\{2, 3\}$ cho $1.5 + 1.5 = 2 + 1$. Ở đây $X_1$ và $X_3$ độc lập khi biết $X_2$, vì khi đó giá trị của một trong hai biến này là chắc chắn.

## Các bất đẳng thức Shannon

Lấy phần 1 và phần 2 cho mọi tập $S$ và $T$, nhân chúng với các số không âm rồi cộng lại. Ta gọi mỗi bất đẳng thức thu được theo cách này là một trong *các bất đẳng thức Shannon*. Với ba biến, một ví dụ là
$$ H(X_1, X_2) + H(X_1, X_3) + H(X_2, X_3) \ge 2 H(X_1, X_2, X_3) , $$
tức là bất đẳng thức @eq:shea-three của mục mở đầu. Để có bất đẳng thức này, hãy dùng phần 2 cho $\{1, 2\}$ và $\{1, 3\}$, rồi cho $\{1\}$ và $\{2, 3\}$:
$$ H(X_{12}) + H(X_{13}) \ge H(X_{123}) + H(X_1) , \qquad H(X_1) + H(X_{23}) \ge H(X_{123}) . $$
Cộng hai bất đẳng thức và giản ước $H(X_1)$. Ở đây $X_{12}$ là cách viết ngắn của $X_{\{1, 2\}}$.

Có bất đẳng thức đúng nào không thu được theo cách này không? @sec:shea-beyond cho câu trả lời. Từ đây đến đó ta không cần gì khác.

::: pitfall pit:shea-supermodular (Khi điều kiện là phần còn lại, bất đẳng thức đổi chiều)
Tính dưới môđun nói rằng một biến mới thêm vào một tập không nhiều entropy hơn so với khi thêm vào một phần của tập đó. Một điều kiện chứa *phần còn lại* của các biến thì có tác dụng ngược lại. Với hai bit $X_1 = X_2$ có $H(X_1) = 1$, ta có $H(X_1 \mid X_2) = 0$ và $H(X_2 \mid X_1) = 0$, nhưng $H(X_1, X_2) = 1$. Vậy hàm $S \mapsto H(X_S \mid X_{[n] \setminus S})$ không có tính cộng tính dưới. Hàm này bằng $H(X_{[n]}) - H(X_{[n] \setminus S})$, và với hàm này bất đẳng thức trong phần 2 luôn đổi chiều.
:::

::: check chk:shea-submodular
1. Cho $X_1$ và $X_2$ là các bit cân đối độc lập và $X_3 = X_1 + X_2$ modulo 2. Liệt kê tám số $H(X_S)$. Với những $S$ và $T$ nào thì hiệu trong phần 2 bằng 1?
2. Dùng phần 2, chỉ ra rằng $H(X_1, X_2, X_3) + H(X_2) \le H(X_1, X_2) + H(X_2, X_3)$.
3. Có thể có $H(X_S) = H(X_T)$ với $S \subseteq T$ và $S \ne T$ không?
:::
