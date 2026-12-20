---
title: "Lời giải"
source: content/F5-computability/11-turing-degrees/solutions.md
source_hash: "2e5e0d88"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tdeg-m-degrees
1. Có. Cả hai tập đều quyết định được, và không tập nào là $\emptyset$ hay $\mathbb{N}$, nên phần 3 của @prop:tdeg-m-order cho một phép quy dẫn theo mỗi chiều.
2. Không. $\overline{K} \le_m K \oplus \overline{K}$ qua $x \mapsto 2x + 1$, nên $\overline{K}$ sẽ là c.e. theo @prop:cenum-union.
3. Phép quy dẫn cần một phần tử $b$ của $B$ và một số $c$ không thuộc $B$. Với $B = \emptyset$ thì không có $b$, và với $B = \mathbb{N}$ thì không có $c$.
:::

::: answer chk:tdeg-creative
1. Không tập nào. Một tập sản sinh không phải là c.e., còn cả hai tập đều là c.e.
2. Trong trường hợp $p(e) \in \mathrm{Thm}_T$: khi đó $d \in B$, nên $T$ chứng minh được $\neg \alpha(\bar{d})$ cũng như $\alpha(\bar{d})$.
3. Mỗi $W_{g^k(e)}$ nằm trong $Y$, nên $p(g^k(e))$ nằm ngoài $W_{g^k(e)}$, và tập này chứa $p(g^j(e))$ với mọi $j < k$.
:::

::: answer chk:tdeg-myhill
1. $h(2n) = 2n + 1$ và $h(2n + 1) = 2n$.
2. Chứng minh rằng chuỗi $x_0, x_1, \dots$ không lặp lại dùng đến nó. Không có nó, chuỗi có thể chạy vòng tròn bên trong miền giá trị của $h$, và bước đó không bao giờ kết thúc.
3. Không, vì một đẳng cấu tính được là một song ánh biến $\{ 0 \}$ lên $\{ 0, 1 \}$, mà một tập có một phần tử thì không có song ánh nào lên một tập có hai phần tử.
:::

::: answer chk:tdeg-simple
1. Không: phần bù của nó hữu hạn.
2. Vạch nằm ở $2e = 4$, và $e = 2$ chỉ được bỏ ra một số lớn hơn $4$. Số chẵn nhỏ nhất lớn hơn $4$ là $6$.
3. Có. $S \cup F$ là c.e., phần bù $\overline{S} \setminus F$ của nó vô hạn, và mọi $W_e$ vô hạn đều giao với $S$, nên nó giao với $S \cup F$.
:::

::: answer chk:tdeg-degrees
1. Có: một chương trình có lời sấm cho $K$ hỏi cùng câu hỏi đó với $\overline{K}$ và đảo ngược câu trả lời, và ngược lại. Không: $K$ và $\overline{K}$ không so sánh được theo $\le_m$, theo @sec:tdeg-m-degrees.
2. Giá trị $1 - y$ chỉ là một bit khi $y \le 1$. Quy tắc của bước 2 cho một bit khác $y$ với mọi $y$.
3. Chứng minh không chỉ ra điều đó. Mỗi bit được cố định bằng một câu trả lời của $\emptyset'$, và một cách dựng c.e. không thể hỏi $\emptyset'$. @sec:tdeg-friedberg-muchnik giải quyết vấn đề này.
:::

::: answer chk:tdeg-friedberg-muchnik
1. Bước 3 của @alg:tdeg-friedberg-muchnik không xem xét các lần chạy của các yêu cầu thấp hơn. $R_0$ đã đưa $1$ vào dưới sự kiềm giữ $4$ của $R_1$, nên lần chạy của $R_1$ có thể đã thay đổi, và quy tắc khởi tạo lại $R_1$ trong mọi trường hợp.
2. Một nhân chứng nằm dưới sự kiềm giữ $r_j$ của một $R_j$ nào đó đọc chính tập của $R_i$ có thể làm thay đổi lần chạy của $R_j$ khi nó đi vào. Một nhân chứng mới nằm trên mọi sự kiềm giữ, và không yêu cầu nào khác giữ nó.
3. $R_0$. Không yêu cầu nào có ưu tiên cao hơn, nên không gì khởi tạo lại nó.
:::

::: answer chk:tdeg-structure
1. Có, theo @thm:tdeg-sacks với $\mathbf{0} < \mathbf{a}$.
2. Không. Nếu $\mathbf{a} = \mathbf{0}'$, thì bậc c.e. $\mathbf{b} \le \mathbf{0}'$ nằm dưới cả hai, và $\mathbf{b} > \mathbf{0}$.
3. Có, theo định lý tách với $\mathbf{b} = \mathbf{0}'$. Cả hai phần đều nằm thực sự dưới $\mathbf{0}'$: nếu một phần là $\mathbf{0}'$, thì phần kia sẽ nằm dưới nó, và chúng sẽ so sánh được.
:::

## Bài tập

::: solution exr:tdeg-antisymmetric
Không. Đặt $f(0) = 1$, $f(1) = 0$ và $f(x) = x$ với $x \ge 2$. Khi đó $f$ là đơn ánh, và nó quy dẫn $\{ 0 \}$ về $\{ 1 \}$ và $\{ 1 \}$ về $\{ 0 \}$. Hai tập này khác nhau. Vậy $\le_m$ chỉ là một tiền thứ tự, và các bậc m là các lớp.
:::

::: solution exr:tdeg-k-join
$x \mapsto 2x$ quy dẫn $K$ về $K \oplus K$. Phần 2 của @prop:tdeg-m-order với $f = g$ là hàm đồng nhất cho $h(2x) = h(2x + 1) = x$, một phép quy dẫn từ $K \oplus K$ về $K$. Tiếp theo, $x \mapsto 2x + 1$ quy dẫn $\overline{K}$ về $K \oplus \overline{K}$, nên tập này không phải là c.e., theo @prop:cenum-union và @prop:cenum-k-ce. Và $x \mapsto 2x$ quy dẫn $\overline{K}$ về phần bù của $K \oplus \overline{K}$, nên phần bù cũng không phải là c.e.
:::

::: solution exr:tdeg-finite-simple
Không, trong cả hai trường hợp. Nếu $S$ quyết định được, thì $\overline{S}$ là c.e. (@thm:cenum-complement). Nếu $\overline{S}$ còn vô hạn, thì nó là một tập c.e. vô hạn nằm trong $\overline{S}$. Một tập hữu hạn là quyết định được.
:::

::: solution exr:tdeg-zero-degree
Một chương trình có lời sấm cho một tập quyết định được có thể bỏ qua lời sấm của nó, nên một tập quyết định được là $\le_T$ mọi tập. Ba tập đã cho đều quyết định được, nên mỗi tập là $\equiv_T \emptyset$ và nằm trong $\mathbf{0}$. Các bậc m của chúng là $\{ \emptyset \}$, $\{ \mathbb{N} \}$ và một bậc thứ ba, theo phần 3 của @prop:tdeg-m-order.
:::

::: solution exr:tdeg-m-not-one
$f(0) = 0$ và $f(x) = 2$ với $x \ne 0$ quy dẫn $\{ 0 \}$ về $\{ 0, 1 \}$. $g(0) = g(1) = 0$ và $g(x) = 1$ với $x \ge 2$ quy dẫn $\{ 0, 1 \}$ về $\{ 0 \}$. Một phép quy dẫn một-một từ $\{ 0, 1 \}$ về $\{ 0 \}$ sẽ biến $0$ và $1$ thành hai phần tử phân biệt của $\{ 0 \}$.
:::

::: solution exr:tdeg-diagonal-creative
Đặt $D = \{ e : \varphi_e(e) = 0 \}$. Tập này là c.e.: chạy $P_e$ trên $e$ và chờ đầu ra $0$. Theo định lý s-m-n, có một hàm toàn phần tính được $g$ sao cho $P_{g(e)}$, trên mọi đầu vào, chạy $P_e$ trên $e$ rồi xuất ra $0$. Khi đó $\varphi_{g(e)}(g(e)) = 0 \iff e \in K$, nên $K \le_m D$. Phần 2 của @prop:tdeg-k-creative làm cho $D$ là sáng tạo.
:::

::: solution exr:tdeg-productive
$\overline{K}$ là sản sinh theo phần 1 của @prop:tdeg-k-creative. Theo định lý s-m-n, lấy $g$ sao cho $P_{g(e)}$, trên mọi đầu vào, chạy $P_e$ trên $e$. Khi đó $W_{g(e)} = \mathbb{N}$ nếu $e \in K$ và $W_{g(e)} = \emptyset$ nếu ngược lại, nên $g$ quy dẫn $\overline{K}$ về $E$. Lấy $h$ sao cho $P_{h(e)}$ trên $x$ chạy $P_e$ trên $e$ trong $x$ bước, lặp mãi nếu lần chạy đã dừng, và dừng nếu chưa. Nếu $e \notin K$, thì $\varphi_{h(e)}$ là toàn phần. Nếu $P_e$ dừng trên $e$ sau $t$ bước, thì $\varphi_{h(e)}(x)$ không xác định với $x \ge t$. Vậy $h$ quy dẫn $\overline{K}$ về $\mathrm{Tot}$. Phần 2 của @prop:tdeg-k-creative hoàn tất chứng minh.
:::

::: solution exr:tdeg-join-lub
$A \le_T A \oplus B$: để quyết định $x \in A$, hãy hỏi về $2x$. Tương tự, $B \le_T A \oplus B$ qua $2x + 1$. Cho $A, B \le_T C$. Để quyết định $z \in A \oplus B$ với lời sấm $C$, viết $z = 2x$ hoặc $z = 2x + 1$, và chạy chương trình có lời sấm cho $A$ hoặc cho $B$ trên $x$. Vậy $A \oplus B \le_T C$. Điều này cũng chỉ ra rằng $\deg(A) \vee \deg(B)$ không phụ thuộc vào cách chọn $A$ và $B$ trong các bậc của chúng.
:::

::: solution exr:tdeg-simple-intersection
$S_1 \cap S_2$ là c.e.: liệt kê cả hai tập và lấy mỗi số khi nó đã xuất hiện trong cả hai danh sách. Phần bù của nó chứa $\overline{S_1}$, nên nó vô hạn. Cho $W_e$ vô hạn. Nếu $W_e \cap S_1$ là một tập hữu hạn $F$, thì $W_e \setminus F$ sẽ là một tập c.e. vô hạn nằm trong $\overline{S_1}$. Vậy $W_e \cap S_1$ là một tập c.e. vô hạn, và nó giao với $S_2$. Do đó $W_e$ giao với $S_1 \cap S_2$.
:::

::: solution exr:tdeg-above-uncountable
Đặt $\mathbf{a} = \deg(A)$. Với mỗi $X \subseteq \mathbb{N}$, $A \le_T A \oplus X$, nên $\deg(A \oplus X) \ge \mathbf{a}$. Ngoài ra $X \le_T A \oplus X$. Vậy theo @prop:tdeg-uncountable, mỗi bậc $\mathbf{d}$ là $\deg(A \oplus X)$ chỉ với đếm được tập $X$. Nếu chỉ có đếm được bậc nằm trên $\mathbf{a}$, thì tập mọi $X$ sẽ là một hợp đếm được của các tập đếm được, trái với @thm:cantor-power-set và @prop:card-countable-union.
:::

::: solution exr:tdeg-injury-bound
$R_i$ hành động nhiều nhất một lần với mỗi nhân chứng. Nó chỉ nhận một nhân chứng mới sau một lần khởi tạo lại, và điều đó chỉ xảy ra khi một $R_j$ nào đó với $j < i$ hành động. Ta chứng minh bằng quy nạp rằng với mọi $i$, $R_i$ hành động nhiều nhất $2^i$ lần. Cho $i \ge 0$ và giả sử điều này đúng với mọi $j < i$. Khi đó $R_i$ có nhiều nhất $1 + \sum_{j < i} 2^j = 2^i$ nhân chứng, nên nó hành động nhiều nhất $2^i$ lần. Với $i = 0$ tổng là rỗng, và $R_0$ hành động nhiều nhất một lần. Trong lần chạy của @sec:tdeg-friedberg-muchnik, $R_0, \dots, R_3$ hành động lần lượt $1$, $2$, $3$ và $2$ lần.
:::

::: solution exr:tdeg-independent
Dùng các yêu cầu $R_n$: $\chi_{A_i} \ne \varphi^{A_j}_e$, trong đó $n$ mã hóa bộ ba $(i, j, e)$ với $i \ne j$ bằng hàm ghép cặp (@alg:rgm-pair). Giữ một xâu $\sigma_k$ cho mỗi $k$; tất cả bắt đầu rỗng, và ở mỗi bước chỉ có hữu hạn xâu khác rỗng. Ở bước $n$, đặt $x = |\sigma_i|$ và hỏi $\emptyset'$ xem có một $\tau'$ nào mở rộng $\sigma_j$ mà $\varphi^{\tau'}_e(x)$ xác định hay không. Sau đó hành động như trong @alg:tdeg-kleene-post, với $\sigma_i$ là xâu của chính mình và $\sigma_j$ là xâu kia. Mỗi $i$ là chỉ số của chính mình cho vô hạn yêu cầu, nên $\sigma_i$ lớn lên không ngừng. Chứng minh của @thm:tdeg-kleene-post chỉ ra rằng $R_n$ được thỏa và rằng mỗi $A_i \le_T \emptyset'$.
:::

::: solution exr:tdeg-relative
Dựng $A_0$ và $B_0$ như trong @alg:tdeg-kleene-post, nhưng để các đối thủ là $\varphi^{C \oplus \tau}_e$. Trong một lần chạy như vậy, một câu hỏi về $2z$ nhận câu trả lời của $C$, và một câu hỏi về $2z + 1$ nhận $\tau(z)$. Câu hỏi của bước 1 bây giờ có dạng $\exists \tau' \, \exists t \, D$ với $D$ quyết định được trong $C$. Vậy tập các câu hỏi này là c.e. trong $C$, và $C'$ trả lời nó theo phần 3 của @thm:ahier-jump. Đặt $A = C \oplus A_0$ và $B = C \oplus B_0$. Khi đó $C \le_T A \le_T C'$ và $C \le_T B \le_T C'$. Nếu $A \le_T B$, thì $\chi_{A_0} = \varphi^{C \oplus B_0}_e$ với một $e$ nào đó, trái với yêu cầu cho $e$. Trường hợp $B \le_T A$ cũng vậy.
:::

::: solution exr:tdeg-effective-inseparable
Theo định lý s-m-n, có một hàm toàn phần tính được $q$ sao cho $P_{q(a, b)}$ trên $x$ liệt kê luân phiên $W_a$ và $W_b$ và chờ $x$. Nếu $x$ xuất hiện trong $W_a$ trước, nó xuất ra $1$; nếu trong $W_b$ trước, nó xuất ra $0$. Đặt $d = q(a, b)$. Nếu $d$ xuất hiện trong $W_a$ trước, thì $\varphi_d(d) = 1$, nên $d \in B \subseteq W_b$, trái với $W_a \cap W_b = \emptyset$. Nếu $d$ xuất hiện trong $W_b$ trước, thì $\varphi_d(d) = 0$, nên $d \in A \subseteq W_a$, lại mâu thuẫn. Vậy $d \notin W_a \cup W_b$. Nếu một tập quyết định được $D$ có $A \subseteq D$ và $B \cap D = \emptyset$, hãy lấy $W_a = D$ và $W_b = \overline{D}$ (@thm:cenum-complement). Khi đó $q(a, b) \notin D \cup \overline{D} = \mathbb{N}$, điều này sai.
:::

::: solution exr:tdeg-post1944
Cho $S$ là siêu đơn. Giả sử một tập c.e. vô hạn $W_e$ nằm trong $\overline{S}$. Đặt $D_n$ chứa số thứ $n$ trong danh sách của $W_e$. Các tập một phần tử này rời nhau, tính được từ $n$, và tất cả đều giao với $\overline{S}$, điều này không thể. Vậy $S$ là đơn. Post đã chỉ ra rằng $K$ không khả quy bảng chân lý về một tập siêu đơn, nên một tập siêu đơn không đầy đủ tt. Các phép quy Turing vẫn còn bỏ ngỏ.
:::

::: solution exr:tdeg-friedberg1957
Friedberg cũng cho mỗi yêu cầu một nhân chứng tại một thời điểm và sắp các yêu cầu theo chỉ số của chúng. Khi một lần chạy với lời sấm hiện tại cho đầu ra $0$, nhân chứng đi vào tập. Các yêu cầu có ưu tiên thấp hơn khi đó lấy các nhân chứng mới nằm trên các số mà lần chạy đã hỏi đến, nên lần chạy được giữ nguyên. Đây là @alg:tdeg-friedberg-muchnik, thuật toán theo dạng hiện đại của [@soare1987].
:::

::: solution exr:tdeg-compute
1. Có $74$ lần hành động, và lần cuối cùng là ở giai đoạn $100$ bởi $R_{99}$, với nhân chứng $107$ và tầm sử dụng $108$. Không yêu cầu nào bị tổn thương. Mỗi lần hành động của $R_i$ đến ở giai đoạn $i + 1$, giai đoạn đầu tiên mà $R_i$ có một nhân chứng, và phép kiểm thử Go kiểm tra điều này. Vậy các lần hành động đến theo thứ tự ưu tiên, và không yêu cầu nào hành động sau khi một yêu cầu thấp hơn đã hành động.
2. Có $78$ lần hành động. `Wait` chỉ cho đầu ra $0$ sau khi lời sấm của nó nhận một phần tử $y \ge x$, nên $R_0$ và $R_1$ hành động muộn. $R_1$ bị tổn thương một lần, $R_2$ hai lần và $R_3$ một lần, như trong @sec:tdeg-friedberg-muchnik.
:::

::: solution exr:tdeg-lean
```lean
open Computability in
example (f g : ℕ →. ℕ) (hf : Partrec f) (hg : Partrec g) : f ≡ᵀ g :=
  ⟨partrec_iff_forall_turingReducible.mp hf g, partrec_iff_forall_turingReducible.mp hg f⟩
```

`partrec_iff_forall_turingReducible` nói rằng $f$ là đệ quy bộ phận khi và chỉ khi $f \le_T g$ với mọi $g$. `TuringEquivalent` là quan hệ $f \le_T g$ và $g \le_T f$, nên cặp gồm hai phép quy dẫn chứng minh nó. Vậy mọi hàm đệ quy bộ phận có cùng một `TuringDegree`, bậc nhỏ nhất, chính là $\mathbf{0}$.
:::
