---
title: "Các máy tung đồng xu"
source: content/D14-computational-complexity/05-randomized-classes/02-bppr-classes.md
source_hash: "c2a0ead9"
translator: agent
reviewed_by: ""
---

Một máy không tất định có hai hàm chuyển, và ở mỗi bước máy có thể dùng hàm nào trong hai hàm cũng được (@def:tihi-ntime). Bây giờ một đồng xu sẽ chọn. Máy vẫn như cũ, nhưng ta đếm các nhánh chấp nhận theo một cách mới.

::: definition def:bppr-machine (Máy xác suất) {lean="none: Mathlib chưa có các máy tung đồng xu"}
Một [[probabilistic-turing-machine|**máy Turing xác suất**]] là một máy có hai hàm chuyển $\delta_0$ và $\delta_1$. Trước bước $i$, máy tung một đồng xu cân đối với kết quả $r_i \in \{0, 1\}$, rồi dùng $\delta_{r_i}$. Các lần tung là độc lập. Máy *chạy trong thời gian đa thức* nếu có một đa thức $p$ sao cho với mỗi đầu vào $x$ và mỗi dãy kết quả tung, máy dừng sau không quá $p(|x|)$ bước.

Với một máy $M$ như vậy, một đầu vào $x$ có độ dài $n$ và một từ $r \in \{0, 1\}^{p(n)}$, gọi $M(x, r)$ là câu trả lời của $M$ trên $x$ khi các kết quả tung là $r$. Nếu $M$ dừng sớm hơn, máy không dùng phần còn lại của $r$. Ta đặt
$$ \Pr[M(x) \text{ chấp nhận}] = \frac{\bigl| \{ r \in \{0, 1\}^{p(n)} : M(x, r) \text{ chấp nhận} \} \bigr|}{2^{p(n)}} . $$ {#eq:bppr-count}
:::

Vậy mọi nhánh tung cùng một số đồng xu, và xác suất là một phép đếm từ. Một đa thức $p$ lớn hơn cho cùng một giá trị, vì khi đó số từ kéo dài là như nhau với mọi từ $r$. Ở một bước có $\delta_0 = \delta_1$, đồng xu không có tác dụng gì. Ta nói rằng máy *tung một đồng xu* ở các bước khác.

Có ba nhận xét về mô hình này:

- Các đồng xu được tung trong khi máy chạy. Một kết quả mà máy còn cần đến phải được ghi vào một băng làm việc.
- Trong một thời gian cố định, máy không thể chọn một trong ba thứ với xác suất mỗi thứ đúng bằng $\frac13$, vì $2^p$ không phải là bội của $3$. Vì vậy ta chọn trong $2^t$ số bằng $t$ lần tung.
- Khi $r$ cố định, máy là tất định. Một máy tất định có $x$ và $r$ trên các băng của mình tính được $M(x, r)$ trong thời gian đa thức.

## Năm lớp

Một máy có sai số quyết định một tập theo nghĩa nào? Có nhiều câu trả lời, và mỗi câu trả lời cho một lớp.

::: definition def:bppr-classes (Các lớp ngẫu nhiên hóa) {lean="none: Mathlib chưa có các lớp định nghĩa bằng đồng xu"}
Cho $A \subseteq \{0, 1\}^*$. Trong mỗi trường hợp dưới đây, $M$ là một máy xác suất chạy trong thời gian đa thức, và điều kiện phải đúng với *mọi* đầu vào $x$.

1. Tập $A$ thuộc [[complexity-class-rp|**lớp RP**]] nếu có một máy $M$ với $\Pr[M(x) \text{ chấp nhận}] \geq \frac12$ khi $x \in A$, và $\Pr[M(x) \text{ chấp nhận}] = 0$ khi $x \notin A$. Lớp $\mathrm{coRP}$ gồm các phần bù của những tập trong $\mathrm{RP}$.
2. Tập $A$ thuộc [[complexity-class-bpp|**lớp BPP**]] nếu có một máy $M$ với $\Pr[M(x) \text{ chấp nhận}] \geq \frac23$ khi $x \in A$, và $\Pr[M(x) \text{ chấp nhận}] \leq \frac13$ khi $x \notin A$.
3. Tập $A$ thuộc [[complexity-class-zpp|**lớp ZPP**]] nếu có một máy $M$ có thêm một trạng thái dừng thứ ba, ứng với câu trả lời “?”, và có hai tính chất sau. Máy không bao giờ bác bỏ một từ $x \in A$, và không bao giờ chấp nhận một từ $x \notin A$. Máy trả lời “?” với xác suất không vượt quá $\frac12$.
4. Tập $A$ thuộc [[complexity-class-pp|**lớp PP**]] nếu có một máy $M$ sao cho $x \in A$ khi và chỉ khi $\Pr[M(x) \text{ chấp nhận}] > \frac12$.
:::

Các chữ cái viết tắt cho các từ tiếng Anh *randomized*, nghĩa là ngẫu nhiên hóa (R), *bounded error, probabilistic*, nghĩa là xác suất với sai số bị chặn (BP), *zero error, probabilistic*, nghĩa là xác suất với sai số không (ZP), và *polynomial time*, nghĩa là thời gian đa thức (chữ P cuối cùng). Các lớp này có nguồn gốc từ bài báo của J. Gill [@gill1977]. @fig:bppr-errors cho thấy các điều kiện.

::: figure fig:bppr-errors {fig=d14-bppr-errors width=0.95}
Tỉ lệ các từ gồm các kết quả tung mà với các từ đó máy trả lời “chấp nhận”, với bốn lớp. Thanh trên cho thấy các giá trị được phép khi $x \in A$, thanh dưới cho thấy các giá trị được phép khi $x \notin A$. Với $\mathrm{BPP}$ có một khoảng trống giữa hai thanh. Với $\mathrm{PP}$ hai thanh gặp nhau tại $\frac12$, và giá trị này ứng với $x \notin A$.
:::

::: example ex:bppr-members (Hai tập)
Tập các bộ ba $\langle A, B, C \rangle$ gồm các ma trận nguyên với $AB = C$ thuộc $\mathrm{coRP}$. Phép kiểm tra Freivalds luôn chấp nhận một bộ ba thuộc tập này, và bác bỏ mỗi bộ ba khác với xác suất ít nhất là $\frac12$.

Tập các đồ thị có một cặp ghép hoàn hảo thuộc $\mathrm{RP}$. Cho $G$ có $n$ đỉnh. Máy lấy số $t$ nhỏ nhất với $2^t \geq 2n$ và, bằng phép chia thử, tìm một số nguyên tố $q \geq 2^t$ có cỡ $O(n)$. Sau đó máy chạy @alg:gmx-tutte-test với các giá trị ngẫu nhiên từ $0$ đến $2^t - 1$. Câu trả lời “có” luôn đúng. Theo @thm:gmx-schwartz-zippel, câu trả lời “không” sai với xác suất không vượt quá $\frac{n}{2^t} \leq \frac12$.
:::

Cả hai tập này cũng thuộc $\mathrm{P}$, nhờ phép nhân thông thường và nhờ một thuật toán của J. Edmonds. Một trường hợp nổi tiếng là tập các số nguyên tố. Năm 1977, R. Solovay và V. Strassen tìm ra một phép kiểm tra cho thấy tập này thuộc $\mathrm{coRP}$ [@solovay1977]. Năm 2004, M. Agrawal, N. Kayal và N. Saxena chứng minh rằng tập này thuộc $\mathrm{P}$ [@agrawal2004].

::: pitfall pit:bppr-average (Trung bình trên các đầu vào)
Cận cho sai số đúng với mỗi đầu vào, và xác suất chỉ lấy theo các đồng xu. Một chương trình tất định trả lời đúng trên $99$ trong $100$ đầu vào không có sai số nhỏ theo nghĩa này. Với mỗi đầu vào, xác suất sai của chương trình là $0$ hoặc $1$, và với một số đầu vào xác suất đó là $1$. Việc lặp lại không giúp được gì.
:::

## Hoàn toàn không có sai số

Các máy của $\mathrm{ZPP}$ không bao giờ sai, nhưng có thể không đưa ra được câu trả lời. Có một cách thứ hai để nhìn lớp này: câu trả lời luôn được đưa ra và luôn đúng, nhưng thời gian phụ thuộc vào các đồng xu. Để làm như vậy, ta cũng cần các máy không dừng trong một thời gian cố định. Một máy như vậy tung một đồng xu trước mỗi bước, và cứ thế không kết thúc. Gọi $T(x)$ là số bước của máy. Việc $T(x) > t$ có đúng hay không chỉ phụ thuộc vào $t$ đồng xu đầu tiên, nên xác suất của biến cố này là một phép đếm như trong @eq:bppr-count.

::: proposition prop:bppr-zpp (Ba dạng của ZPP) {lean="none: Mathlib chưa có các lớp định nghĩa bằng đồng xu"}
Với một tập $A \subseteq \{0, 1\}^*$, các phát biểu sau tương đương.

1. Ta có $A \in \mathrm{ZPP}$.
2. Ta có $A \in \mathrm{RP} \cap \mathrm{coRP}$.
3. Có một máy xác suất và một đa thức $q$ sao cho với mỗi đầu vào $x$, máy dừng với xác suất $1$, mỗi lần chạy có dừng đều cho câu trả lời đúng, và $\mathbb{E}[T(x)] \leq q(|x|)$.
:::

::: proof
*Từ 1 đến 2.* Cho $M$ là một máy cho $A \in \mathrm{ZPP}$. Nếu ta đổi câu trả lời “?” thành “bác bỏ”, thì một từ $x \in A$ vẫn được chấp nhận với xác suất ít nhất là $\frac12$, và một từ $x \notin A$ không bao giờ được chấp nhận. Vậy $A \in \mathrm{RP}$. Nếu ta đổi câu trả lời “?” thành “chấp nhận”, thì một từ $x \in A$ luôn được chấp nhận, và một từ $x \notin A$ bị bác bỏ với xác suất ít nhất là $\frac12$. Vậy $A \in \mathrm{coRP}$.

*Từ 2 đến 1.* Cho $M_1$ là một máy chứng tỏ $A \in \mathrm{RP}$. Cho $M_2$ là một máy chứng tỏ $A \in \mathrm{coRP}$: máy này luôn chấp nhận mỗi từ $x \in A$, và bác bỏ mỗi từ $x \notin A$ với xác suất ít nhất là $\frac12$. Chạy cả hai máy với các đồng xu mới. Nếu $M_1$ chấp nhận thì chấp nhận. Nếu $M_2$ bác bỏ thì bác bỏ. Hai việc này không thể cùng xảy ra, vì việc thứ nhất cho thấy $x \in A$ và việc thứ hai cho thấy $x \notin A$. Trong mọi trường hợp còn lại, trả lời “?”. Xác suất của câu trả lời này không vượt quá $\frac12$: với $x \in A$ là nhờ $M_1$, và với $x \notin A$ là nhờ $M_2$.

*Từ 1 đến 3.* Chạy $M$ lặp đi lặp lại, mỗi lần với các đồng xu mới, cho đến khi câu trả lời khác “?”. Câu trả lời này đúng. Lần chạy thứ $i + 1$ diễn ra với xác suất không vượt quá $2^{-i}$. Mỗi lần chạy mất không quá $p'(|x|)$ bước với một đa thức $p'$, kể cả việc xóa các băng. Vậy
$$ \mathbb{E}[T(x)] \leq \sum_{i \geq 0} 2^{-i} \, p'(|x|) = 2 p'(|x|) , $$
và xác suất để không lần chạy nào cho câu trả lời là $0$.

*Từ 3 đến 1.* Ta có thể lấy $q$ có các hệ số là số nguyên không âm, và $q(n) \geq n + 1$. Thêm vào máy một đồng hồ $2 q(|x|)$ bước (@lem:tihi-clock). Nếu đồng hồ ngắt lần chạy, câu trả lời là “?”. Một lần chạy như vậy không nói gì về $x$, nên không có câu trả lời sai nào phát sinh. Mọi câu trả lời khác đều đúng. Theo @thm:markov-inequality,
$$ \Pr[T(x) > 2 q(|x|)] \leq \frac{\mathbb{E}[T(x)]}{2 q(|x|)} \leq \frac12 . $$
Máy có đồng hồ dừng với mọi dãy kết quả tung sau $O(q(|x|))$ bước.
:::

Câu trả lời “?” ở một lần chạy bị ngắt là quan trọng. Nếu thay vào đó đồng hồ cho câu trả lời “bác bỏ”, thì máy có thể sai trên một từ $x \in A$ nào đó, và khi đó máy chỉ chứng tỏ $A \in \mathrm{RP}$.

## Giữa P và PSPACE

Một máy cho $\mathrm{P}$ bỏ qua các đồng xu của mình, nên $\mathrm{P} \subseteq \mathrm{ZPP}$. Theo @prop:bppr-zpp, $\mathrm{ZPP}$ nằm trong $\mathrm{RP}$. Để có $\mathrm{RP} \subseteq \mathrm{BPP}$, ta chạy máy hai lần và chấp nhận nếu một trong hai lần chạy chấp nhận. Một từ $x \in A$ được chấp nhận với xác suất ít nhất là $\frac34 \geq \frac23$, và một từ $x \notin A$ không bao giờ được chấp nhận.

Hơn nữa, $\mathrm{RP} \subseteq \mathrm{NP}$. Ta cho máy đoán các kết quả tung. Có một nhánh chấp nhận $x$ khi và chỉ khi $\Pr[M(x) \text{ chấp nhận}] > 0$, và bất đẳng thức này đúng khi và chỉ khi $x \in A$. Sự khác nhau giữa hai lớp là *số* từ tốt: với $\mathrm{NP}$ chỉ cần một từ, còn với $\mathrm{RP}$ cần một nửa số từ.

::: proposition prop:bppr-pp (Vị trí của PP) {lean="none: Mathlib chưa có các lớp định nghĩa bằng đồng xu"}
Ta có $\mathrm{NP} \subseteq \mathrm{PP} \subseteq \mathrm{PSPACE}$ và $\mathrm{BPP} \subseteq \mathrm{PP}$.
:::

::: proof
Quan hệ $\mathrm{BPP} \subseteq \mathrm{PP}$ suy ra ngay từ các định nghĩa, vì $\frac13 \leq \frac12 < \frac23$.

*NP nằm trong PP.* Cho $A \in \mathrm{NP}$. Theo @prop:tihi-np, có một máy không tất định $N$ quyết định $A$, và mọi nhánh của $N$ dừng trong vòng $p(n)$ bước. Máy mới tung một đồng xu $b$. Nếu $b = 1$, máy chấp nhận. Nếu $b = 0$, máy chạy $N$ với các đồng xu làm các lựa chọn, và chấp nhận nếu nhánh này của $N$ chấp nhận. Giả sử có $a$ từ trong $2^{p(n)}$ từ lựa chọn dẫn tới việc chấp nhận. Khi đó
$$ \Pr[\text{chấp nhận}] = \frac12 + \frac{a}{2^{p(n) + 1}} . $$
Với $x \in A$, ta có $a \geq 1$ và xác suất này lớn hơn $\frac12$. Với $x \notin A$, xác suất này đúng bằng $\frac12$, và điều đó được tính là bác bỏ.

*PP nằm trong PSPACE.* Cho $M$ là một máy cho $A \in \mathrm{PP}$ với $p(n)$ bước. Một máy tất định xét lần lượt mọi từ $r$ có độ dài $p(n)$. Với mỗi từ, máy chạy $M(x, r)$, lần nào cũng dùng lại cùng các ô, và đếm số lần chấp nhận. Từ $r$, bộ đếm và phần làm việc của $M$ cần $O(p(n))$ ô. Cuối cùng máy chấp nhận nếu bộ đếm lớn hơn $2^{p(n) - 1}$.
:::

Trong $\mathrm{PP}$, trường hợp hòa phiếu được tính là bác bỏ. Vì vậy một máy cho phần bù trước hết phải loại bỏ các trường hợp hòa phiếu (@exr:bppr-pp-complement).

Khoảng cách giữa $\frac12$ và $\frac12 + 2^{-p(n)-1}$ quá nhỏ để có thể nhận ra sau một số lần chạy bị chặn bởi một đa thức. Đó là sự khác nhau giữa $\mathrm{PP}$ và $\mathrm{BPP}$, và mục tiếp theo diễn đạt sự khác nhau này một cách chính xác.

::: check chk:bppr-classes
1. Một máy cho $A$ chấp nhận mỗi từ $x \in A$ với xác suất ít nhất là $\frac{1}{10}$, và mỗi từ $x \notin A$ với xác suất $0$. Tập $A$ có thuộc $\mathrm{RP}$ không?
2. Trong các lớp $\mathrm{RP}$, $\mathrm{BPP}$, $\mathrm{ZPP}$ và $\mathrm{PP}$, với những lớp nào ta thấy ngay từ định nghĩa rằng lớp đó đóng với phép lấy phần bù?
3. Một máy không có đồng hồ có thời gian trung bình $n^2$ và không bao giờ sai. Xác suất để máy cần nhiều hơn $10 n^2$ bước lớn nhất là bao nhiêu?
:::
