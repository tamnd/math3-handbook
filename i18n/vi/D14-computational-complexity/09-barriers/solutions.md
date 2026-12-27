---
title: "Lời giải"
source: content/D14-computational-complexity/09-barriers/solutions.md
source_hash: "de0179d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:barr-opening
1. Chứng minh đó sẽ chỉ ra $\mathrm{P}^A \neq \mathrm{PSPACE}^A$ với mỗi $A$. Nhưng $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{PSPACE}^{\mathrm{TQBF}}$, vì cả hai lớp đều bằng $\mathrm{PSPACE}$ (@exr:barr-np-pspace).
2. Một công thức ở dạng $2$-CNF cho một đồ thị các phép kéo theo giữa các literal, và một máy trong thời gian đa thức quyết định được tính thỏa được từ đồ thị này. Thuật toán này đọc công thức. Lập luận kia chỉ nói về các phép gán và giá trị của chúng, nên nó bỏ qua điều này.
3. Không. Chứng minh của định lý phân cấp thời gian tương đối hóa được, nên $\mathrm{P}^A \neq \mathrm{EXP}^A$ với mỗi $A$. Rào cản chỉ nói về những phát biểu sai với một lời sấm nào đó.
:::

::: answer chk:barr-relativizing
1. Nó không thể rỗng: tập rỗng thuộc $\mathrm{P}$, và một phép quy dẫn biến mỗi từ thành cùng một công thức không thỏa được chỉ ra $\emptyset \leq_p \mathrm{SAT}$. Nó có thể quyết định được: mỗi tập quyết định được nằm ngoài $\mathrm{PSPACE}$ đều dùng được, vì $\mathrm{SAT}$ và $\mathrm{TQBF}$ thuộc $\mathrm{PSPACE}$. Những tập như vậy tồn tại theo định lý phân cấp không gian.
2. Chứng minh của định lý Savitch đi qua các cấu hình, và băng câu hỏi là một phần của cấu hình. Nếu các ô của nó không được tính, một máy với $O(\log n)$ ô làm việc có thể viết một câu hỏi có độ dài $n^5$, hoặc dài hơn. Khi đó sẽ có nhiều hơn $2^{O(\log n)}$ cấu hình rất nhiều, và một cấu hình ở giữa sẽ không vừa trong không gian của phép mô phỏng.
3. Có. Một máy tất định đi qua mọi từ lựa chọn có độ dài $p(n)$, lần lượt từng từ, và tự hỏi các câu hỏi của mỗi đường đi. Việc này mất thời gian $2^{O(p(n))}$ với mọi lời sấm.
:::

::: answer chk:barr-random-oracle
1. Với $n = 1$ ta có $N = 2$, nên $\Pr[Z_1] = (\frac12)^2 = \frac14$. Với $n = 2$ ta có $N = 4$, nên $\Pr[Z_2] = (\frac34)^4 = \frac{81}{256}$.
2. Phép đếm các cặp dùng điều $x$ là chứng cứ duy nhất trong $B = A \cup W_x$, nên $B$ xác định $x$. Nếu $A$ đã có năm chứng cứ, thì $B$ có sáu, và có thể có tới sáu cặp cho cùng một $B$. Khi đó $B$ có thể xuất hiện với xác suất lớn hơn $\Pr[A = B]$, và bổ đề không còn đúng.
3. Một độ dài chỉ cho một lỗi với xác suất ít nhất $\frac18$, và một máy có thể đúng với xác suất $\frac78$. Nhiều độ dài cho cận $(\frac78)^r$ với mỗi $r$, và chỉ cận này dần tới $0$.
:::

::: answer chk:barr-natural
1. Nó kiến thiết: tính bảng của hàm chẵn lẻ và so sánh, trong thời gian $O(2^n)$. Nó không lớn: $\mathcal{P}_n$ có một hàm, và $1 < 2^{-cn} \cdot 2^{2^n}$ với mỗi $c$ và $n$ đủ lớn.
2. Ở đây $d = 1$. Một hàm thuộc $\mathcal{D}_2$ nếu nó có ít nhất một giá trị $1$ và không có hai từ kề nhau cùng có giá trị $1$. Đó là bốn hàm có đúng một giá trị $1$, cùng với $x_1 \oplus x_2$ và phủ định của nó. Vậy $\mathcal{D}_2$ có $6$ hàm.
3. Nó lớn: có $\binom{N}{N/2} \geq 2^N/(N + 1)$ hàm như vậy, với $N = 2^n$, và $N + 1 \leq 2^{2n}$. Nó không hữu ích: hàm $x_1$ có giá trị $1$ trên một nửa số từ, và cỡ của nó là $0$.
:::

::: answer chk:barr-razborov-rudich
1. Phép thử phải quyết định liệu $g \in \mathcal{P}_m$ từ toàn bộ bảng của $g$. Với $m = k$ việc này cần một mạch có cỡ $2^{O(k)}$, nhưng một phép thử chỉ được có không quá $2^{k^\varepsilon}$ cổng. Vậy bước "$C$ là một phép thử được phép" không còn đúng.
2. Sau khi cắt, các hàm của họ có cỡ $k^b \leq m^{2b/\varepsilon}$. Số mũ $2b/\varepsilon$ phụ thuộc vào họ, và họ có thể là một họ bất kỳ thuộc $\mathrm{P/poly}$. Vậy chứng minh cần Điều kiện 3 cho một số mũ mà nó không biết trước.
3. $m = \lceil (10^8)^{1/4} \rceil = 100$. Vậy $2^m = 2^{100}$, còn $2^{k^\varepsilon} = 2^{10^4}$ lớn hơn rất nhiều.
:::

::: answer chk:barr-mcsp
1. Bảng $0110$ là bảng của $x_1 \oplus x_2$. Hàm này không là hằng và không là một biến, nên cỡ của nó khác $0$, và một cổng cho $\oplus$ tính được nó. Vậy $\langle 0110, 0 \rangle \notin \mathrm{MCSP}$ và $\langle 0110, 1 \rangle \in \mathrm{MCSP}$.
2. Một bảng có độ dài $8$ là bảng của một hàm ba biến. Cỡ lớn nhất của một hàm như vậy là $4$ (@sec:ckts-opening). Vậy câu trả lời là $s \geq 4$.
3. Tính chất "cỡ lớn hơn $n^2$" là lớn, nhưng nó không hữu ích đối với $\mathrm{P/poly}$: nó chứa những hàm có cỡ $n^3$. Điều kiện 3 đòi một cỡ lớn hơn $n^k$ với mỗi $k$, và cận $\lfloor 2^n/(2n) \rfloor$ lớn hơn mỗi $n^k$ khi $n$ đủ lớn. Vậy chứng minh sẽ không đúng với $n^2$.
:::

::: answer chk:barr-algebrization
1. Đa thức là $x_1 + x_2 - x_1 x_2$, và giá trị của nó tại $(3, 3)$ là $-3 = 2$. Cách thứ hai: tổng của $\delta_{01}$, $\delta_{10}$ và $\delta_{11}$ tại $(3, 3)$ là $(-2) \cdot 3 + 3 \cdot (-2) + 9 = -3 = 2$.
2. Chỉ có một tập $A$, và $w$ được đưa vào $A$. Các đa thức trên mọi trường phải mở rộng cùng một tập này, nên cùng một từ phải được giấu khỏi các câu hỏi trên mọi trường.
3. Đa thức $\delta_w$ không nhất thiết bằng $0$ tại những điểm mà $P_i$ đã hỏi. Chẳng hạn $\delta_{01}(3, 3) = (1 - 3) \cdot 3 = 4$ trên $\mathbb{F}_5$. Khi đó mở rộng mới sẽ đổi câu trả lời cho một câu hỏi trước đó, và lần chạy của $P_i$ sẽ thay đổi.
:::

::: answer chk:barr-ways-around
1. Không. Với lời sấm $B$ kết quả $\mathrm{P} \neq \mathrm{NP}$ vẫn đúng, nên không dòng nào buộc phải sai, và phép thử không tìm thấy gì.
2. Tính chất đó không lớn, vì $2^{-2^{n/2}}$ nhỏ hơn $2^{-cn}$ rất nhiều. Vậy chứng minh tránh được rào cản của các chứng minh tự nhiên.
3. Phép thử cần một lời sấm mà với nó $\mathrm{P} \neq \mathrm{NP}$ trở thành sai. Với một lời sấm ngẫu nhiên, $\mathrm{P}^A \neq \mathrm{NP}^A$ vẫn đúng (@thm:barr-random-oracle).
:::

::: answer chk:barr-link-prf
1. @def:barr-family nói về các hàm có giá trị $0$ và $1$. Với cả $k$ bit, các giá trị sẽ là những từ, và phép thử sẽ so sánh $f_y$ với một hàm ngẫu nhiên có giá trị là từ. Một phép thử cho một bit là một phép thử cho $k$ bit mà bỏ qua các bit còn lại, nên bit đầu tiên là dạng dễ chứng minh hơn.
2. Lợi thế là trung bình theo các từ ngẫu nhiên. Vậy có một cách chọn cố định các từ cho lợi thế ít nhất bằng trung bình. Các mạch không cần tính đều, nên một mạch có thể chứa các từ này như những hằng, không tốn cổng nào.
:::

## Lời giải

::: solution exr:barr-nl-conl
Cho $L \in \mathrm{NL}^A$, được quyết định bởi một máy $N$ với lời sấm $A$ trong không gian $O(\log n)$. Một cấu hình của $N$ gồm trạng thái, vị trí của các đầu đọc, băng làm việc và băng câu hỏi. Mọi ô đã ghé qua đều được tính vào không gian, nên một cấu hình có $O(\log n)$ bit, và số cấu hình là đa thức theo $n$.

Chứng minh của @thm:spcx-immerman-szelepcsenyi đếm các cấu hình đạt được trong $i$ bước. Nó chỉ dùng $N$ ở một dòng: "kiểm tra liệu $c'$ có đến từ $c$ trong một bước hay không". Nếu $c$ ở trạng thái hỏi, trạng thái tiếp theo phụ thuộc vào câu trả lời cho từ trên băng câu hỏi của $c$. Máy đếm viết từ này lên băng câu hỏi của chính nó và hỏi $A$. Việc này dùng $O(\log n)$ ô. Mọi dòng khác xử lý các bộ đếm và các cấu hình, và chúng không thay đổi. Vậy $\overline{L} \in \mathrm{NL}^A$, và $\mathrm{NL}^A = \mathrm{coNL}^A$.

Băng câu hỏi phải được tính vào không gian, vì các bộ đếm và các cấu hình được lưu chỉ có $O(\log n)$ bit nếu một cấu hình có $O(\log n)$ bit. Với một băng câu hỏi dài, sẽ có quá nhiều cấu hình để đếm bằng những bộ đếm như vậy.
:::

::: solution exr:barr-p-poly
Cho $P$ quyết định $L$ với lời sấm $A$ trong thời gian $t(n)$, một đa thức. Mạch của @thm:ckts-from-machines có một hàng nút cho mỗi bước, và nó tính hàng $i + 1$ từ hàng $i$. Băng câu hỏi thêm $t(n)$ ô vào mỗi hàng, với các ký hiệu $0$, $1$ và ô trống, và từ trên băng là phần đứng trước ô trống đầu tiên.

Tại mỗi bước $i$, đặt $t(n)$ cổng cho $A$, mỗi cổng cho một độ dài $m \leq t(n)$. Cổng cho $m$ đọc $m$ ô đầu tiên của băng câu hỏi. Một mạch nhỏ kiểm tra liệu ô $m$ không trống và ô $m + 1$ trống, và chọn câu trả lời của cổng cho $m$ này. Câu trả lời này được dùng nếu trạng thái là trạng thái hỏi. Các cổng cho $A$ được tính không quá $t(n) \cdot t(n) \cdot (t(n) + 1)$ cổng, và phần còn lại như trong @thm:ckts-from-machines. Vậy cỡ là đa thức, và $L \in \mathrm{P/poly}^A$.
:::

::: solution exr:barr-count-tables
(a) Một bảng có $2^n$ vị trí, mỗi vị trí có $2$ giá trị, nên có $2^{2^n}$ bảng.

(b) Có $16$ hàm của hai biến. Các hàm phụ thuộc vào nhiều nhất một biến là hai hằng, $x_1$, $\neg x_1$, $x_2$ và $\neg x_2$. Vậy có $16 - 6 = 10$ hàm phụ thuộc vào cả hai biến.

(c) Ít nhất $2^{-cn} \cdot 2^{2^n} = 2^{-10} \cdot 2^{1024} = 2^{1014}$ hàm.
:::

::: solution exr:barr-and
(a) Theo @eq:barr-multilinear, mở rộng là $\delta_{11} = x_1 x_2$. Tại $(3, 3)$ giá trị là $9 = 4$ trong $\mathbb{F}_5$.

(b) Đa thức $x_1 (1 - x_1)$ bằng $0$ tại $x_1 = 0$ và tại $x_1 = 1$. Vậy $x_1 x_2 + x_1 (1 - x_1)$ cũng mở rộng $f$, và bậc của nó theo $x_1$ là $2$. Giá trị của nó tại $(3, 3)$ là $4 + 3 \cdot (-2) = -2 = 3$. Giá trị này khác $4$, nên mở rộng bậc $2$ không duy nhất.
:::

::: solution exr:barr-bpp
(a) Như trong @sec:barr-random-oracle, có một danh sách $M_1, M_2, \dots$ các máy xác suất có lời sấm và có đồng hồ, phủ $\mathrm{BPP}^A$ với mỗi $A$. Một hợp đếm được của các biến cố có xác suất $0$ có xác suất $0$. Vậy chỉ cần cố định một $M = M_i$ và chỉ ra: với xác suất $1$, nếu $M$ với lời sấm $A$ có xác suất lỗi không quá $\frac13$ trên mọi đầu vào, thì tập của nó thuộc $\mathrm{P}^A$.

Theo @thm:bppr-amplification, có một máy $M'$ với cận thời gian $q(n)$, một đa thức, lấy đa số của $O(n)$ lần chạy của $M$. Nếu $M$ có xác suất lỗi không quá $\frac13$ trên $x$, thì $M'$ có xác suất lỗi không quá $4^{-n}$ trên $x$. Gọi $D$ là máy tất định làm như sau trên $x$ với $|x| = n$. Với $j < q(n)$, nó hỏi từ $u_{x, j} = x \, b_j \, 1^{q(n) + 1 - n - l}$, trong đó $b_j$ là $j$ viết ở hệ nhị phân với $l = \lceil \log_2 q(n) \rceil + 1$ chữ. Các từ này có độ dài $q(n) + 1$ và đôi một khác nhau. Sau đó $D$ chạy $M'$ với các câu trả lời làm đồng xu.

Cố định $x$, và cố định các câu trả lời của $A$ cho mọi từ có độ dài không quá $q(n)$. Khi đó lần chạy của $M'$ chỉ hỏi những từ đã cố định, và các đồng xu độc lập và phân phối đều. Vậy nếu $M$ có xác suất lỗi không quá $\frac13$ trên $x$, thì $D$ sai trên $x$ với xác suất không quá $4^{-n}$. Gọi $F_x$ là biến cố $M$ có xác suất lỗi không quá $\frac13$ trên $x$ và $D$ sai trên $x$. Khi đó $\Pr[F_x] \leq 4^{-n}$, và
$$ \sum_x \Pr[F_x] \leq \sum_{n \geq 0} 2^n 4^{-n} < \infty . $$
Theo @thm:borel-cantelli-first, với xác suất $1$ chỉ có hữu hạn biến cố $F_x$ xảy ra. Nếu bây giờ $M$ có lỗi bị chặn trên mọi đầu vào, thì $D$ chỉ sai trên hữu hạn đầu vào. Một máy giữ các đầu vào này cùng câu trả lời của chúng trong một bảng hữu hạn, và chạy $D$ trên mọi đầu vào khác, quyết định tập của $M$. Vậy tập này thuộc $\mathrm{P}^A$.

(b) Với xác suất $1$ ta có $\mathrm{P}^A \neq \mathrm{NP}^A$ (@thm:barr-random-oracle), và với xác suất $1$ ta có $\mathrm{BPP}^A \subseteq \mathrm{P}^A$ theo (a). Cả hai biến cố cùng xảy ra với xác suất $1$, nên có một $A$ thuộc cả hai. Với $A$ này ta có $\mathrm{P}^A = \mathrm{BPP}^A \neq \mathrm{NP}^A$.
:::

::: solution exr:barr-np-pspace
(a) Ta chỉ ra $\mathrm{PSPACE}^A \subseteq \mathrm{PSPACE} \subseteq \mathrm{P}^A \subseteq \mathrm{NP}^A \subseteq \mathrm{PSPACE}^A$.

- $\mathrm{PSPACE}^A \subseteq \mathrm{PSPACE}$. Cho $M$ dùng không gian $s(n)$, một đa thức. Mỗi câu hỏi có độ dài không quá $s(n)$, vì băng câu hỏi được tính vào không gian. Một máy không có lời sấm chạy $M$, và với mỗi câu hỏi $u$, nó quyết định liệu $u \in \mathrm{TQBF}$ trong không gian $r(|u|)$ với một đa thức $r$ (@thm:spcx-tqbf), mỗi lần dùng lại cùng các ô. Không gian là $O(s(n) + r(s(n)))$.
- $\mathrm{PSPACE} \subseteq \mathrm{P}^A$. Với $L \in \mathrm{PSPACE}$ có một phép quy dẫn $f$ sao cho $x \in L$ khi và chỉ khi $f(x) \in \mathrm{TQBF}$ (@thm:spcx-tqbf). Một máy tính $f(x)$ trong thời gian đa thức, viết nó lên băng câu hỏi và hỏi.
- $\mathrm{P}^A \subseteq \mathrm{NP}^A$ đúng vì một máy tất định là một máy không tất định.
- $\mathrm{NP}^A \subseteq \mathrm{PSPACE}^A$. Một máy đi qua mọi từ lựa chọn và chạy máy của $\mathrm{NP}^A$ với từng từ, dùng lại cùng các ô. Các câu hỏi của nó có độ dài đa thức.

(b) Theo (a), $\mathrm{NP}^A = \mathrm{P}^A$. Lớp $\mathrm{P}^A$ đóng với phép lấy phần bù: đổi chỗ trạng thái chấp nhận và trạng thái bác bỏ. Vậy $\mathrm{coNP}^A = \mathrm{P}^A = \mathrm{NP}^A$. Với $\Sigma_k^{p, A}$: một tập thuộc lớp này có dạng $x \in L$ khi và chỉ khi $\exists y_1 \forall y_2 \dots Q y_k \; R(x, y_1, \dots, y_k)$, với các từ $y_j$ có độ dài đa thức và $R \in \mathrm{P}^A$. Một máy trong không gian đa thức đi qua mọi giá trị của $y_1, \dots, y_k$ bằng một phép đệ quy có độ sâu $k$, và quyết định $R$ trong không gian đa thức như trong (a). Vậy $\Sigma_k^{p, A} \subseteq \mathrm{PSPACE} = \mathrm{P}^A$, và $\mathrm{P}^A \subseteq \Sigma_k^{p, A}$ là hiển nhiên.

(c) Ở bước đầu tiên, $\mathrm{PSPACE}^A \subseteq \mathrm{PSPACE}$. Không có quy tắc này, một máy trong không gian đa thức có thể viết một câu hỏi có độ dài $2^{p(n)}$ và nhận giá trị của một công thức có độ dài này trong một bước. Khi đó cận $r(|u|)$ sẽ không là đa thức theo $n$.
:::

::: solution exr:barr-zero-one
Với mỗi từ $w$, gọi $X_w$ là câu trả lời của $A$ cho $w$. Đây là các bit cân đối độc lập. Gọi $E$ là biến cố $\mathrm{P}^A = \mathrm{NP}^A$.

Cho $A$ và $A'$ chỉ khác nhau tại hữu hạn từ. Một máy với lời sấm $A$ có thể mô phỏng một máy với lời sấm $A'$: nó giữ hữu hạn từ bị thay đổi trong các trạng thái của mình, và hỏi $A$ về mọi từ khác. Việc này không tốn thời gian. Vậy $\mathrm{P}^A = \mathrm{P}^{A'}$ và $\mathrm{NP}^A = \mathrm{NP}^{A'}$, và $A \in E$ khi và chỉ khi $A' \in E$.

Cố định $m$, và gọi $\phi(A)$ là tập không có từ nào có độ dài nhỏ hơn $m$ và bằng $A$ tại mọi từ khác. Khi đó $A$ và $\phi(A)$ khác nhau tại hữu hạn từ, nên $A \in E$ khi và chỉ khi $\phi(A) \in E$. Ánh xạ $\phi$ chỉ phụ thuộc vào các bit $X_w$ với $|w| \geq m$. Vậy $E$ thuộc σ-đại số của các bit này, với mỗi $m$. Nói cách khác, $E$ là một biến cố đuôi của dãy các bit độc lập, và theo @thm:indep-kolmogorov-01 nó có xác suất $0$ hoặc $1$.

Lập luận này cũng đúng cho $\mathrm{NP}^A = \mathrm{coNP}^A$, và cho mỗi phát biểu về các lớp không thay đổi khi lời sấm thay đổi tại hữu hạn từ.
:::

::: solution exr:barr-mcsp-np
(a) Mã hóa một mạch có $g$ cổng như một danh sách các cổng. Với mỗi cổng, cho biết một trong $16$ hàm của hai bit, bằng $4$ bit, và hai đầu vào của nó, là các số trong số $n$ đầu vào và các cổng đứng trước, mỗi số bằng $\lceil \log_2 (n + g) \rceil$ bit. Đặt $g_0 = \min(s, \lfloor 13 \cdot 2^n / n \rfloor)$. Mỗi hàm có cỡ không quá $13 \cdot 2^n / n$ (@prop:ckts-upper), nên cặp thuộc $\mathrm{MCSP}$ khi và chỉ khi một mạch có không quá $g_0$ cổng tính được bảng. Chứng chỉ có $O(g_0 \log (n + g_0)) = O(2^n)$ bit, nên độ dài của nó tuyến tính theo $N = 2^n$. Phép kiểm tra tính giá trị của mạch tại mỗi từ trong $2^n$ từ, với $O(g_0)$ bước trên một máy có chi phí đa thức thông thường cho việc truy cập các cổng, và so sánh kết quả với bảng. Việc này mất thời gian đa thức theo $N$, và đầu vào có độ dài ít nhất $N$.

(b) Cho $C$ có $c$ cổng. Nếu $s \geq c$, câu trả lời là có. Ngược lại, $\langle C, s \rangle$ thuộc tập khi và chỉ khi
$$ \exists D \ \forall x \in \{0, 1\}^n : \; D \text{ có không quá } s \text{ cổng và } D(x) = C(x) . $$
Mã của $D$ có ít hơn $c$ cổng, nên độ dài của nó là đa thức theo độ dài của đầu vào. Từ $x$ có $n$ chữ. Điều kiện bên trong được kiểm tra trong thời gian đa thức. Vậy tập này thuộc $\Sigma_2^p$.
:::

::: solution exr:barr-not-useful
(a) Một máy đọc chữ đầu tiên của bảng, nên tính chất này kiến thiết. Đúng một nửa số hàm có $f(0^n) = 0$, nên nó lớn với $c = 1$. Hằng $0$ có tính chất này, với cỡ $0$. Vậy nó không hữu ích.

(b) Một máy đếm các chữ $1$ trong bảng trong thời gian $O(2^n \cdot n)$. Đổi giá trị tại $0^n$: đây là một song ánh giữa các hàm có một số lẻ và các hàm có một số chẵn giá trị $1$. Vậy đúng một nửa số hàm có tính chất này, và nó lớn với $c = 1$. Hàm $x_1 \wedge \dots \wedge x_n$ có giá trị $1$ trên đúng một từ, và nó có một mạch với $n - 1$ cổng. Vậy tính chất này không hữu ích đối với $\mathrm{P/poly}$.

Đối với các phép tuyển của các phép hội, nó cũng không hữu ích: $x_1 \wedge \dots \wedge x_n$ là một phép tuyển của một phép hội, với cỡ $1$.
:::

::: solution exr:barr-not-large
(a) Một máy tính bảng của hàm chẵn lẻ và của phủ định của nó rồi so sánh, trong thời gian $O(2^n \cdot n)$. Vậy $\mathcal{P}$ kiến thiết. Nó có $2$ hàm, và $2 < 2^{-cn} \cdot 2^{2^n}$ với mỗi $c$ và $n$ đủ lớn, nên nó không lớn. Theo @thm:ckts-parity, mỗi mạch độ sâu $d$ cho hàm chẵn lẻ có nhiều hơn $2^{\varepsilon n^{1/(d-1)}}$ cổng, với một $\varepsilon > 0$ nào đó và $n$ đủ lớn. Số này lớn hơn mỗi $n^k$ khi $n$ đủ lớn. Một mạch cho phủ định cho một mạch cho hàm chẵn lẻ với thêm một cổng ở trên cùng, nên cùng một cận đúng cho phủ định, sai khác một cổng. Vậy $\mathcal{P}$ hữu ích đối với các mạch độ sâu $d$.

(b) Gọi $\pi$ là hàm chẵn lẻ, và ghép mỗi hàm $f$ với $f \oplus \pi$. Đây là một song ánh cấp $2$ không có điểm bất động, vì $\pi \neq 0$. Vậy các hàm chia thành các cặp $\{f, g\}$ với $f \oplus g = \pi$. Giả sử cả $f$ và $g$ đều có mạch độ sâu $d$ với không quá $S$ cổng. Khi đó
$$ \pi = (f \wedge \neg g) \vee (\neg f \wedge g) $$
có một mạch độ sâu $d + 3$ với không quá $2S + 5$ cổng: hai cổng NOT, hai cổng AND và một cổng OR. Điều này không thể xảy ra. Vậy trong mỗi cặp có nhiều nhất một hàm có mạch như vậy, và ít nhất một nửa số hàm không có.

Tính chất "không có mạch độ sâu $d$ với không quá $S$ cổng" là lớn và hữu ích. Nhưng lập luận không cho một phép thử nhanh cho nó. Một phép thử đi qua mọi mạch nhỏ mất thời gian $2^{\Theta(S \log S)}$, và với $S = n^k$, $k \geq 2$, thời gian này không phải $2^{O(n)}$. Vậy ta không biết tính chất này có kiến thiết hay không, và chứng minh không tự nhiên.
:::

::: solution exr:barr-unique
(a) Với $n = 0$, đa thức là một hằng số, và nó bằng $0$ tại từ rỗng. Cho $n \geq 1$, và viết $q = q_0 + x_n q_1$, trong đó $q_0$ và $q_1$ đa tuyến tính theo $x_1, \dots, x_{n-1}$. Đặt $x_n = 0$: khi đó $q_0$ bằng $0$ tại mọi từ có độ dài $n - 1$, nên $q_0 = 0$ theo quy nạp. Đặt $x_n = 1$: khi đó $q_0 + q_1 = q_1$ bằng $0$ tại mọi từ này, nên $q_1 = 0$. Vậy $q = 0$.

(b) Gọi $V$ là không gian các đa thức này. Một cơ sở của nó là các đơn thức $x_1^{e_1} \cdots x_n^{e_n}$ với mọi $e_i \leq 2$, nên $\dim V = 3^n$. Ánh xạ $V \to \mathbb{F}_p^{2^n}$ lấy các giá trị tại các từ là tuyến tính, và nó là toàn ánh, vì các đa thức đa tuyến tính của @eq:barr-multilinear cho mọi giá trị. Vậy hạt nhân của nó có số chiều $3^n - 2^n$. Các đa thức mở rộng một hàm đã cho tạo thành một lớp kề của hạt nhân. Có $p^{3^n - 2^n}$ đa thức như vậy.
:::

::: solution exr:barr-up
(a) Mỗi giai đoạn của chứng minh @thm:phie-baker-gill-solovay thêm nhiều nhất một từ, và từ đó có độ dài $n_i$. Vậy $B$ có nhiều nhất một từ ở mỗi độ dài. Máy cho $L_B$ đoán một từ có độ dài $n$, hỏi nó và chấp nhận sau $q_{\mathrm{yes}}$. Các nhánh chấp nhận của nó ứng với các từ có độ dài $n$ trong $B$, nên có nhiều nhất một đường. Do đó $L_B \in \mathrm{UP}^B$, và $L_B \notin \mathrm{P}^B$.

(b) Các nhánh chấp nhận trên $1^{10}$ ứng với các chứng cứ có độ dài $10$. Đặt $N = 1024$ và $q = \frac1N$. Các chứng cứ độc lập, mỗi chứng cứ có xác suất $q$. Không có chứng cứ nào với xác suất $(1 - q)^N \approx 0.36770$. Có đúng một chứng cứ với xác suất $N q (1 - q)^{N - 1} = (1 - q)^{1023} \approx 0.36806$. Tổng xấp xỉ $0.7358$.

(c) Gọi $U_n$ là biến cố có nhiều nhất một chứng cứ có độ dài $n$, và đặt $N = 2^n$. Như trong (b),
$$ \Pr[U_n] = \left(1 - \tfrac1N\right)^N + \left(1 - \tfrac1N\right)^{N - 1} \leq e^{-1} \left(1 + \tfrac{N}{N - 1}\right) \leq \tfrac{7}{3e} < 0.86 $$
với $N \geq 4$, theo $1 - t \leq e^{-t}$. Các biến cố $U_n$ phụ thuộc vào các từ có độ dài $2n$, nên chúng độc lập. Do đó $\Pr[U_2 \cap \dots \cap U_r] \leq 0.86^{r - 1}$, và số này tiến tới $0$. Vậy máy có nhiều nhất một nhánh chấp nhận trên mọi đầu vào với xác suất $0$.
:::

::: solution exr:barr-fix-polynomial
(a) Ánh xạ từ $V$ đến các giá trị tại $\{0, 1, c\}^n$ là tuyến tính. Ta chỉ ra rằng hạt nhân của nó bằng $0$, bằng quy nạp theo $n$. Với $n = 0$ điều này là rõ. Viết $q = q_0 + x_n q_1 + x_n^2 q_2$, với các $q_j$ theo $n - 1$ biến và có bậc không quá $2$ theo mỗi biến. Cho $q$ bằng $0$ trên $\{0, 1, c\}^n$, và cố định $a \in \{0, 1, c\}^{n-1}$. Đa thức $t \mapsto q(a, t)$ có bậc không quá $2$ và có ba nghiệm khác nhau $0, 1, c$, nên nó bằng $0$, và $q_0(a) = q_1(a) = q_2(a) = 0$. Theo quy nạp $q_0 = q_1 = q_2 = 0$, nên $q = 0$. Vì vậy hai đa thức có cùng các giá trị tại các điểm này thì trùng nhau.

(b) Không gian $V$ có số chiều $3^n$. Một ánh xạ tuyến tính từ $V$ đến $K^m$ với $m < 3^n$ có hạt nhân khác $0$. Vậy có hai đa thức khác nhau của $V$ có cùng các giá trị tại $m$ điểm này.

(c) Các đa thức mở rộng hàm đã biết tạo thành một lớp kề của không gian $W$ gồm các đa thức trong $V$ bằng $0$ tại mọi từ. Theo @exr:barr-unique (chứng minh của nó đúng trên mọi trường), $\dim W = 3^n - 2^n$. Có $3^n - 2^n$ điểm của $\{0, 1, c\}^n$ không phải là từ, và chúng là đủ: cùng với các giá trị đã biết tại các từ, chúng cho mọi giá trị trên $\{0, 1, c\}^n$, và (a) áp dụng được. Ít điểm hơn thì không đủ: một ánh xạ tuyến tính từ $W$ đến $K^m$ với $m < 3^n - 2^n$ có hạt nhân khác $0$, nên có hai mở rộng trùng nhau tại các điểm này và tại mọi từ.
:::

::: solution exr:barr-parity-natural
Ta có $2^{r(n)} \geq 2 n^2$.

*Kiến thiết.* Một khối lập phương con có số chiều $r$ được cho bởi $n - r$ chữ cái cố định và các giá trị của chúng. Có nhiều nhất $3^n$ khối lập phương con, vì mỗi chữ cái được cố định bằng $0$, được cố định bằng $1$, hoặc tự do. Với mỗi khối lập phương con, máy đọc $2^r$ giá trị của $f$ trên nó và kiểm tra xem chúng có bằng nhau không. Thời gian là $3^n \cdot \mathrm{poly}(2^n) = 2^{O(n)}$. Nếu $r(n) > n$ thì không có khối lập phương con nào có số chiều này, và mọi hàm đều thuộc $\mathcal{R}_n$.

*Lớn.* Một hàm ngẫu nhiên là hằng trên một khối lập phương con cố định có số chiều $r$ với xác suất $2 \cdot 2^{-2^r} \leq 2^{1 - 2n^2}$. Theo cận hợp, nó là hằng trên một khối lập phương con như vậy với xác suất không quá $3^n \cdot 2^{1 - 2n^2}$. Số này nhỏ hơn $\frac12$ với mọi $n \geq 1$. Vậy ít nhất một nửa số hàm thuộc $\mathcal{R}_n$, và $\mathcal{R}$ lớn với $c = 1$.

*Hữu ích.* Cố định $d$ và $k$, và lấy $\delta$ và $n_0$ từ sự kiện đã cho. Cho $n \geq n_0$ đủ lớn để $n^\delta \geq r(n)$. Cho $f$ có một mạch có độ sâu $d$ với không quá $n^k$ cổng. Cố định một số đầu vào sao cho mạch trở thành hằng và ít nhất $n^\delta$ đầu vào vẫn tự do. Khi đó $f$ là hằng trên một khối lập phương con có số chiều ít nhất $n^\delta$. Cố định thêm các đầu vào cho đến khi còn $r(n)$ đầu vào tự do: $f$ là hằng trên một khối lập phương con có số chiều $r(n)$, nên $f \notin \mathcal{R}_n$.

*Hàm chẵn lẻ.* Trên mỗi khối lập phương con có số chiều ít nhất $1$, hàm chẵn lẻ nhận cả hai giá trị, vì việc đổi một chữ cái tự do làm đổi giá trị của nó. Vậy hàm chẵn lẻ thuộc $\mathcal{R}_n$ với mọi $n$.
:::

::: solution exr:barr-factoring
(a) Cho $\mathrm{MCSP} \in \mathrm{BPP}$. Theo @thm:ckts-adleman, $\mathrm{MCSP}$ có các mạch có cỡ đa thức. Vậy tính chất $\mathcal{H}$ trong chứng minh của @cor:barr-mcsp được quyết định từ bảng bởi các mạch có cỡ $2^{O(n)}$. Chứng minh của @thm:barr-razborov-rudich chỉ dùng Điều kiện 1 ở một chỗ: nó cần một mạch có cỡ $2^{O(m)}$ quyết định liệu $g' \in \mathcal{P}_m$ có đúng hay không. Các mạch này đáp ứng mục đích đó. Vậy chứng minh vẫn đúng, và với mỗi $\varepsilon > 0$, không có họ nào trong $\mathrm{P/poly}$ là giả ngẫu nhiên đối với các mạch có cỡ $2^{k^\varepsilon}$.

(b) Cho $\mathrm{MCSP} \in \mathrm{BPP}$, và cho $\delta > 0$. Nếu với mọi $n$ đủ lớn không có mạch nào có cỡ $2^{n^\delta}$ phân tích được một phần $2^{-n^\delta}$ của các tích, thì sự kiện đã cho cho một họ giả ngẫu nhiên, mâu thuẫn với (a). Vậy giả thiết đó sai: với vô hạn $n$ có một mạch như vậy.
:::

::: solution exr:barr-np-conp-oracle
*Tập này thuộc cả hai lớp.* Cho $A$ có đúng một từ ở mỗi độ dài $n \geq 1$, và đặt $L_A = \{ 1^n : n \geq 1, \text{ từ có độ dài } n \text{ trong } A \text{ bắt đầu bằng } 1 \}$. Một máy đoán một từ $w$ có độ dài $n$, hỏi nó, và chấp nhận nếu $w \in A$ và $w$ bắt đầu bằng $1$. Máy có một nhánh chấp nhận khi và chỉ khi $1^n \in L_A$, nên $L_A \in \mathrm{NP}^A$. Một máy thứ hai bác bỏ ngay nếu đầu vào không có dạng $1^n$ với $n \geq 1$. Nếu không, nó đoán $w$, hỏi nó, và chấp nhận nếu $w \in A$ và $w$ bắt đầu bằng $0$. Máy này quyết định phần bù của $L_A$, nên $L_A \in \mathrm{coNP}^A$.

*Cách xây dựng.* Dùng danh sách $P_1, P_2, \dots$ của @sec:phie-two-oracles. Chọn $n_1 < n_2 < \dots$ với $n_{i+1} > p_i(n_i)$ và $p_i(n_i) < 2^{n_i - 1}$. Với mỗi độ dài $m < n_1$, đưa $0^m$ vào $A$. Ở giai đoạn $i$, mọi độ dài dưới $n_i$ đã được quyết định. Chạy $P_i$ trên $1^{n_i}$ với lời sấm trả lời như $A$ cho các từ ngắn hơn $n_i$ và trả lời "không" cho mọi từ dài hơn. Nó hỏi không quá $p_i(n_i)$ từ.

- Với $m = n_i$: có $2^{n_i - 1} > p_i(n_i)$ từ có độ dài $n_i$ bắt đầu bằng $1$, và cũng chừng ấy từ bắt đầu bằng $0$. Nếu $P_i$ đã chấp nhận, đưa vào $A$ một từ chưa được hỏi bắt đầu bằng $0$. Nếu nó đã bác bỏ, đưa vào một từ chưa được hỏi bắt đầu bằng $1$.
- Với $n_i < m < n_{i+1}$: có $2^m > p_i(n_i)$ từ có độ dài $m$. Đưa vào $A$ một từ mà $P_i$ không hỏi.

Khi đó mỗi độ dài nhận đúng một từ. Mọi từ có độ dài ít nhất $n_i$ mà $P_i$ đã hỏi đều không thuộc $A$, nên $P_i$ với lời sấm $A$ cho cùng câu trả lời trên $1^{n_i}$ như ở giai đoạn $i$. Nếu nó chấp nhận, thì từ có độ dài $n_i$ bắt đầu bằng $0$ và $1^{n_i} \notin L_A$. Nếu nó bác bỏ, thì $1^{n_i} \in L_A$. Vậy không $P_i$ nào quyết định $L_A$, và $L_A \notin \mathrm{P}^A$.
:::

::: solution exr:barr-size-random
(a) Phép thử `TestCounts` trong `examples/D14/barriers/barriers_test.go` tính `Size(3, Table(f))` cho cả $256$ bảng và đếm các cỡ $0, 1, 2, 3, 4$. Các số đếm là $5, 33, 114, 80, 24$, như trong @sec:ckts-opening.

(b) Giá trị trung bình là
$$ \frac{0 \cdot 5 + 1 \cdot 33 + 2 \cdot 114 + 3 \cdot 80 + 4 \cdot 24}{256} = \frac{597}{256} \approx 2.33 . $$

(c) Hàm $x_1 \oplus x_2 \oplus x_3$ có cỡ $2$: hai cổng $\oplus$ tính được nó, và nó không phải là hằng, không phải là một biến và không phải là hàm của một cổng. Vậy xác suất là $\frac{114 + 80 + 24}{256} = \frac{218}{256} = \frac{109}{128} \approx 0.85$.
:::

::: solution exr:barr-lean
Mọi số hạng của tổng, trừ số hạng cho $w = v$, đều bằng $0$, vì với $w \neq v$ có một chữ cái $i$ với $w_i \neq v_i$, và nó cho một thừa số $0$. Số hạng cho $v$ là $f(v)$, vì mỗi thừa số bằng $1$.

```lean
import Mathlib

open Finset

theorem extension_agrees {R : Type*} [CommRing R] {n : ℕ} (f : (Fin n → Bool) → R)
    (v : Fin n → Bool) :
    (∑ w, f w * ∏ i, (if w i then (if v i then (1 : R) else 0)
      else 1 - (if v i then (1 : R) else 0))) = f v := by
  rw [Finset.sum_eq_single v]
  · simp
  · intro w _ hw
    obtain ⟨i, hi⟩ : ∃ i, w i ≠ v i := by
      by_contra h
      push_neg at h
      exact hw (funext h)
    rw [Finset.prod_eq_zero (Finset.mem_univ i)]
    · simp
    · cases hw' : w i <;> cases hv : v i <;> simp_all
  · intro h
    exact absurd (Finset.mem_univ v) h
```
:::
