---
title: "Khi hai poset làm cùng một việc"
source: content/F9-forcing/04-forcing-posets/07-fpos-embeddings.md
source_hash: "9b2264a2"
translator: agent
reviewed_by: ""
---

Hai poset có thể trông khác nhau mà vẫn cho cùng các đối tượng generic.

## Cùng bốn điểm cuối

Hãy so sánh $\operatorname{Fn}(2, 2)$ với cây gồm mọi dãy số không và số một có độ dài không vượt quá 2. Poset thứ nhất có chín điều kiện, poset thứ hai có bảy. Cây này thiếu các điều kiện ${\cdot}0$ và ${\cdot}1$, vì nó quyết định vị trí 0 trước. Nhưng dưới mỗi điều kiện của cả hai poset đều có một trong bốn điều kiện $00$, $01$, $10$ và $11$. Một bộ lọc generic chứa một trong bốn điều kiện này, và khi đó ta biết toàn bộ bộ lọc. @fig:fpos-embedding cho thấy phần chung.

::: figure fig:fpos-embedding {fig=f9-fpos-embedding width=0.98}
Hai poset có cùng một phần trù mật, được tô màu. Bên trái: $\operatorname{Fn}(2, 2)$. Bên phải: cây gồm các dãy có độ dài không vượt quá 2.
:::

## Hai loại ánh xạ

::: definition def:fpos-embedding (Phép nhúng trù mật và phép nhúng đầy đủ)
Cho $\mathbb{P}$ và $\mathbb{Q}$ là các poset forcing. Một ánh xạ $i: \mathbb{P} \to \mathbb{Q}$ là một *phép nhúng đầy đủ* nếu với mọi $p, p' \in \mathbb{P}$ và $q \in \mathbb{Q}$:

1. nếu $p \le p'$ thì $i(p) \le i(p')$;
2. nếu $p \perp p'$ thì $i(p) \perp i(p')$;
3. có một điều kiện $r \in \mathbb{P}$ sao cho với mỗi $r' \le r$, điều kiện $i(r')$ tương thích với $q$. Một $r$ như vậy được gọi là một *thu gọn* (reduction) của $q$ về $\mathbb{P}$.

Ánh xạ $i$ là một **phép nhúng trù mật** nếu nó có các tính chất 1 và 2, và với mỗi $q \in \mathbb{Q}$ có một $r \in \mathbb{P}$ với $i(r) \le q$.
:::

Tính chất 1 cũng cho điều ngược lại của tính chất 2: nếu $r$ là một mở rộng chung của $p$ và $p'$ thì $i(r)$ là một mở rộng chung của $i(p)$ và $i(p')$. Ta không đòi hỏi $i$ là đơn ánh, cũng không đòi hỏi rằng từ $i(p) \le i(p')$ suy ra $p \le p'$. Một phép nhúng trù mật là đầy đủ: nếu $i(r) \le q$ thì $i(r') \le i(r) \le q$ với mọi $r' \le r$. Ánh xạ $e: \mathbb{P} \to \operatorname{RO}(\mathbb{P})^+$ của @thm:fpos-completion là một phép nhúng trù mật.

::: example ex:fpos-embeddings (Trù mật, đầy đủ, hoặc không thuộc loại nào)
*Trù mật.* Ánh xạ bao hàm từ $2^{<\omega}$ vào $\operatorname{Fn}(\omega, 2)$. Một hàm bộ phận hữu hạn có thể được mở rộng cho đến khi miền xác định của nó là một số $n$. Hai dãy không tương thích trong cây có giá trị khác nhau tại một vị trí chung, nên chúng cũng không tương thích trong $\operatorname{Fn}(\omega, 2)$.

*Đầy đủ nhưng không trù mật.* Ánh xạ bao hàm từ $\operatorname{Fn}(E, 2)$ vào $\operatorname{Fn}(\omega, 2)$, trong đó $E$ là tập các số chẵn. Không có điều kiện nào có miền xác định chỉ gồm các số chẵn mà nằm dưới $\{(1, 0)\}$. Nhưng mỗi $q \in \operatorname{Fn}(\omega, 2)$ có thu gọn $r = q \restriction E$. Nếu $r' \in \operatorname{Fn}(E, 2)$ và $r' \supseteq r$ thì $r' \cup q$ là một điều kiện.

*Không đầy đủ.* Đặt $p = \{(0, 0)\}$, và lấy ánh xạ bao hàm từ $\{\mathbb{1}, p\}$ vào $\operatorname{Fn}(\omega, 2)$. Điều kiện $q = \{(0, 1)\}$ không có thu gọn: $p$ là một mở rộng của $\mathbb{1}$ và của $p$, và $p \perp q$.
:::

## Các bộ lọc generic được chuyển theo

::: lemma lem:fpos-dense-embedding (Phép nhúng và bộ lọc generic)
Cho $\mathbb{P}$, $\mathbb{Q}$ và ánh xạ $i: \mathbb{P} \to \mathbb{Q}$ là các phần tử của $M$. Với $G \subseteq \mathbb{P}$, đặt $G^* = \{q \in \mathbb{Q} : i(p) \le q \text{ với một } p \in G\}$.

1. Cho $i$ là một phép nhúng đầy đủ. Nếu $H$ là một bộ lọc generic trên $\mathbb{Q}$ đối với $M$, thì $i^{-1}[H]$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.
2. Cho $i$ là một phép nhúng trù mật. Nếu $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, thì $G^*$ là một bộ lọc generic trên $\mathbb{Q}$ đối với $M$.
3. Cho $i$ là một phép nhúng trù mật. Các ánh xạ $G \mapsto G^*$ và $H \mapsto i^{-1}[H]$ giữa các bộ lọc generic trên $\mathbb{P}$ và các bộ lọc generic trên $\mathbb{Q}$ là nghịch đảo của nhau. Giả sử một mô hình bắc cầu của ZF nhận $M$ làm tập con. Khi đó mô hình này chứa $G$ khi và chỉ khi nó chứa $G^*$.
:::

::: proof
*Phần 1.* Đặt $G = i^{-1}[H]$. Trước hết ta chỉ ra rằng $G \cap D \ne \emptyset$ với mỗi tập con trù mật $D \in M$ của $\mathbb{P}$. Tập $i[D]$ thuộc $M$, và nó tiền trù mật trong $\mathbb{Q}$: cho $q \in \mathbb{Q}$ có thu gọn $r$, và lấy $d \le r$ với $d \in D$. Khi đó $i(d)$ tương thích với $q$. Theo @prop:fpos-equivalent, $H$ chứa một $i(d)$ với $d \in D$, và $d \in G \cap D$.

Bây giờ ta chỉ ra rằng $G$ là một bộ lọc. Tập $G$ đóng lên trên theo tính chất 1 của $i$. Tập này khác rỗng, vì nó gặp tập trù mật $\mathbb{P}$, nên $\mathbb{1} \in G$. Cho $p, p' \in G$. Tập
$$ D = \{r \in \mathbb{P} : r \perp p, \text{ hoặc } r \perp p', \text{ hoặc đồng thời } r \le p \text{ và } r \le p'\} $$
thuộc $M$ và trù mật. Lấy $r \in G \cap D$. Nếu $r \perp p$ thì $i(r) \perp i(p)$, nhưng cả hai đều thuộc $H$. Vậy trường hợp này không thể xảy ra, và trường hợp $r \perp p'$ cũng không thể xảy ra. Do đó $r$ là một mở rộng chung của $p$ và $p'$ trong $G$.

*Phần 2.* Tập $G^*$ đóng lên trên và chứa $\mathbb{1}$. Nếu $i(p) \le q$ và $i(p') \le q'$ với $p, p' \in G$, thì $i(r)$ là một mở rộng chung của $q$ và $q'$ trong $G^*$, trong đó $r \in G$ là một mở rộng chung của $p$ và $p'$. Bây giờ cho $D \in M$ là một tập mở trù mật của $\mathbb{Q}$. Theo @prop:fpos-equivalent, chỉ cần gặp các tập như vậy là đủ. Đặt $E = \{p \in \mathbb{P} : i(p) \in D\}$. Ta chỉ ra rằng $E$ trù mật. Cho trước $p$, lấy $d \in D$ với $d \le i(p)$, và lấy $p'$ với $i(p') \le d$. Khi đó $i(p') \in D$, vì $D$ mở. Các điều kiện $p$ và $p'$ tương thích, vì $i(p') \le i(p)$. Một mở rộng chung $r$ của chúng thỏa mãn $i(r) \le i(p')$, nên $r \in E$ và $r \le p$. Vậy có một $p \in G \cap E$, và $i(p) \in G^* \cap D$.

*Phần 3.* Ta có $G \subseteq i^{-1}[G^*]$, và cả hai tập là các bộ lọc generic theo phần 1 và phần 2. Vậy chúng bằng nhau theo phần 3 của @prop:fpos-dense-below. Theo cùng cách đó, $(i^{-1}[H])^* \subseteq H$, vì $H$ đóng lên trên, và do đó hai tập này bằng nhau. Mỗi tập trong hai tập $G$ và $G^*$ có thể được tính từ tập kia bằng ánh xạ $i \in M$.
:::

Vậy nhờ ánh xạ bao hàm từ $2^{<\omega}$ vào $\operatorname{Fn}(\omega, 2)$, ta có thể dùng poset nào trong hai poset này cũng được để có một số thực mới. Một bộ lọc generic trên cây là một nhánh.

## Một poset đếm được duy nhất

Mọi poset đếm được mà mỗi điều kiện có hai mở rộng không tương thích đều làm cùng một việc.

::: theorem thm:fpos-countable-atomless (Các poset đếm được không có nguyên tử)
Cho $\mathbb{P}$ là một poset forcing đếm được mà mỗi điều kiện có hai mở rộng không tương thích. Khi đó có một phép nhúng trù mật từ cây $\omega^{<\omega}$ vào $\mathbb{P}$.
:::

Đây là chứng minh khó nhất của mục này. Ở lần đọc đầu bạn có thể bỏ qua nó.

::: proof
*Bước 1.* Cho $D$ là một tập mở trù mật và $q \in \mathbb{P}$. Ta khẳng định rằng có một tập vô hạn $A \subseteq D$ gồm các mở rộng đôi một không tương thích của $q$, sao cho mỗi mở rộng của $q$ tương thích với một $a \in A$ nào đó.

Cho $r_0, s_0$ là hai mở rộng không tương thích của $q$, cho $r_1, s_1$ là hai mở rộng không tương thích của $s_0$, và cứ thế tiếp tục. Khi đó $r_0, r_1, r_2, \dots$ đôi một không tương thích, vì $r_m \perp s_m$ và $r_n \le s_m$ với $m < n$. Chọn $d_n \le r_n$ với $d_n \in D$. Tập $\{d_0, d_1, \dots\}$ là một phản xích vô hạn trong $D$ nằm dưới $q$. Ta mở rộng nó thành một phản xích $A$ tối đại trong số mọi phản xích gồm các phần tử của $D$ nằm dưới $q$. Nếu có một $r \le q$ không tương thích với bất kỳ $a \in A$ nào, thì ta có thể thêm vào $A$ một mở rộng $d \le r$ với $d \in D$, mâu thuẫn. Vậy $A$ là tập cần tìm.

*Bước 2.* Đặt $\mathbb{P} = \{p_0, p_1, p_2, \dots\}$, trong đó cho phép lặp lại. Tập $D_n = \{q : q \le p_n \text{ hoặc } q \perp p_n\}$ là mở và trù mật. Ta định nghĩa $j: \omega^{<\omega} \to \mathbb{P}$ bằng đệ quy theo độ dài. Đặt $j(\emptyset) = \mathbb{1}$. Nếu $s$ có độ dài $n$ và $j(s)$ đã được định nghĩa, lấy một tập $A_s \subseteq D_n$ như trong Bước 1 với $q = j(s)$, và cho $j(s^\frown 0), j(s^\frown 1), \dots$ là một danh sách không lặp lại các phần tử của $A_s$.

*Bước 3.* Ánh xạ $j$ là một phép nhúng trù mật. Nếu $t$ mở rộng $s$ thì $j(t) \le j(s)$ theo phép dựng. Nếu $s$ và $t$ không tương thích, thì có một dãy $u$ và các số $k \ne l$ sao cho $s$ mở rộng $u^\frown k$ và $t$ mở rộng $u^\frown l$. Vì $j(u^\frown k) \perp j(u^\frown l)$, ta cũng có $j(s) \perp j(t)$.

Với tính chất cuối cùng, ta chỉ ra bằng quy nạp theo $n$ rằng với mỗi $p \in \mathbb{P}$ có một dãy $s$ có độ dài $n$ sao cho $p$ tương thích với $j(s)$. Với $n = 0$, khẳng định này đúng, vì $j(\emptyset) = \mathbb{1}$. Nếu $r$ là một mở rộng chung của $p$ và $j(s)$, thì $r$ tương thích với một phần tử nào đó của $A_s$, nên $p$ tương thích với một $j(s^\frown k)$ nào đó. Bây giờ cho $p = p_n$, và lấy $s$ có độ dài $n + 1$ sao cho $j(s)$ tương thích với $p_n$. Vì $j(s) \in D_n$, ta được $j(s) \le p_n$.
:::

Nếu $\mathbb{P} \in M$ đếm được trong $M$ thì định lý này đúng trong $M$, và $M$ có một ánh xạ $j$ như vậy. Cùng với @lem:fpos-dense-embedding, ta thấy rằng mỗi poset như vậy cho cùng các mở rộng của $M$ như $\omega^{<\omega}$. Vậy một hàm generic trên $\operatorname{Fn}(\omega, 2)$ cho một hàm generic trên $\operatorname{Fn}(\omega, \omega)$, và ngược lại.

::: example ex:fpos-tree-code (Từ các số tự nhiên đến các bit)
Với $\mathbb{P} = 2^{<\omega}$, ta có thể viết ra một phép nhúng trù mật. Đặt $j(k_0, k_1, \dots, k_{m - 1}) = 0^{k_0}\, 1\, 0^{k_1}\, 1 \cdots 0^{k_{m - 1}}\, 1$, trong đó $0^k$ là dãy gồm $k$ số 0. Ví dụ, $j(2, 0, 3) = 00110001$. Các giá trị là dãy rỗng và mọi dãy kết thúc bằng 1. Mỗi $s$ có mở rộng $s^\frown 1$ thuộc loại này, nên ảnh của $j$ trù mật. Nếu hai dãy số khác nhau lần đầu ở vị trí $m$, thì một giá trị có số 1 tiếp theo ở chỗ mà giá trị kia vẫn còn là 0. Vậy hai giá trị này không tương thích.
:::

::: pitfall
Hai poset có thể cho cùng các đối tượng generic mà không có phép nhúng trù mật nào từ poset này vào poset kia. Nếu bạn không tìm được phép nhúng nào, hãy so sánh các bổ sung đầy đủ của chúng.
:::

::: check chk:fpos-embeddings
1. Đặt $E$ là tập các số chẵn và $q = \{(0, 1), (1, 0), (4, 0)\}$. Tìm hai thu gọn của $q$ về $\operatorname{Fn}(E, 2)$.
2. Trong @ex:fpos-tree-code, hãy tính $j(0, 0, 2)$ và tìm $s$ với $j(s) = 0101$. Những dãy bit vô hạn nào không đến từ một hàm $\omega \to \omega$?
3. Cho $i: \mathbb{P} \to \mathbb{Q}$ là một phép nhúng trù mật, và giả sử $\mathbb{P}$ không có nguyên tử. Chỉ ra rằng $\mathbb{Q}$ không có nguyên tử.
:::
