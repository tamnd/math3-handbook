---
title: "Chèn thêm ký hiệu, và những điều chưa biết"
source: content/D14-computational-complexity/01-time-hierarchy/08-tihi-padding.md
source_hash: "baf52c56"
translator: agent
reviewed_by: ""
---

## Các từ dài hơn

Thời gian của một máy được tính theo độ dài đầu vào của nó. [[padding-argument|**Phương pháp chèn thêm ký hiệu**]] dùng điều này. Sau mỗi từ của một tập, ta viết thêm nhiều ký hiệu đến mức một máy chậm cho tập đó trở thành nhanh theo độ dài mới. Khi đó một phát biểu về các cận thời gian nhỏ cho một phát biểu về các cận lớn.

::: proposition prop:tihi-padding (Các đẳng thức đi lên) {lean="none: Mathlib chưa có các lớp thời gian"}
1. Nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{EXP} = \mathrm{NEXP}$.
2. Nếu $\mathrm{DTIME}(n^2) = \mathrm{NTIME}(n^2)$, thì $\mathrm{DTIME}(T) = \mathrm{NTIME}(T)$ với mỗi $T$ dựng được theo thời gian sao cho $T(n) \geq n^2$ với mọi $n$.
:::

::: proof
Trong cả hai phần, một quan hệ bao hàm là hiển nhiên.

1. Giả sử $N$ quyết định $A$ trong thời gian $c \, 2^{n^k}$ với $k \geq 1$. Tập đã chèn thêm ký hiệu $A'$ gồm các từ $x \, 0 \, 1^s$ với $x \in A$ và $s = 2^{|x|^k}$. Một máy không tất định quyết định $A'$ trong thời gian đa thức như sau. Nó tìm chữ số $0$ cuối cùng của đầu vào và từ $x$ đứng trước chữ số này, rồi đếm các chữ số một đứng sau bằng bộ đếm nhị phân. Nó tính $|x|^k$ và kiểm tra xem $\operatorname{bin}(s)$ có phải là một chữ số $1$ với $|x|^k$ chữ số không hay không, chỉ đi tới hết $\operatorname{bin}(s)$. Nếu $s$ sai, máy bác bỏ. Nếu $s$ đúng, máy chạy $N$ trên $x$, và việc này mất không quá $c \, 2^{|x|^k} = c \, s$ bước. Vậy $A' \in \mathrm{NP}$, và theo giả thiết $A' \in \mathrm{P}$.

Bây giờ ta quyết định $A$ mà không đoán. Trên $x$ có độ dài $n$, viết từ $x \, 0 \, 1^s$ với $s = 2^{n^k}$. Độ dài của từ này là $m = n + 1 + 2^{n^k} \leq 2^{n^k + n + 1}$. Một máy cho $A'$ mất không quá $c' m^d \leq c' \, 2^{d(n^k + n + 1)}$ bước trên từ này, nên $A \in \mathrm{EXP}$.

2. Giả sử $N$ quyết định $A$ trong thời gian $c \, T$. Đặt $g(n) = \lceil \sqrt{T(n)} \, \rceil$, và cho $A'$ gồm các từ $x \, 0 \, 1^s$ với $x \in A$ và $s = g(|x|)$. Từ $\operatorname{bin}(T(n))$ máy tìm ra $\operatorname{bin}(g(n))$ lần lượt từng chữ số, trong thời gian đa thức theo $\log T(n)$. Vậy nó tính $g(n)$ trong $O(T(n))$ bước.

Ta chỉ ra rằng $A' \in \mathrm{NTIME}(m^2)$. Trên một đầu vào có độ dài $m$, tìm chữ số $0$ cuối cùng, từ $x$ đứng trước, và số $s$ các chữ số một đứng sau, trong $O(m)$ bước. Sau đó tính $g(|x|)$ với một đồng hồ cho $c'' m^2$ bước, trong đó $c''$ lớn đến mức phép tính này mất không quá $c'' \, T(|x|)$ bước. Nếu đồng hồ hết giờ hoặc nếu $g(|x|) \neq s$, bác bỏ. Nếu không, chạy $N$ trên $x$. Nếu $s = g(|x|)$, thì $T(|x|) \leq s^2 \leq m^2$. Vậy với một từ đúng, đồng hồ không hết giờ, và lần chạy của $N$ mất không quá $c \, m^2$ bước.

Theo giả thiết, một máy tất định quyết định $A'$ trong $O(m^2)$ bước. Để quyết định $A$, viết $x \, 0 \, 1^{g(n)}$ trong $O(T(n))$ bước rồi chạy máy này. Vì $T(n) \geq n^2$ và $T(n) \geq 1$, ta có $n \leq g(n)$ và $1 \leq g(n) \leq 2\sqrt{T(n)}$. Vậy $m = n + 1 + g(n) \leq 3 \, g(n) \leq 6 \sqrt{T(n)}$, và lần chạy mất $O(m^2) = O(T(n))$ bước. Vậy $A \in \mathrm{DTIME}(T)$.
:::

Phần 2 dùng hai lần việc $T$ dựng được: để kiểm tra một từ đã chèn thêm ký hiệu và để viết ra một từ như vậy.

::: example ex:tihi-padding (Một tập thuộc $\mathrm{NTIME}(2^n)$)
Giả sử một máy $N$ quyết định $A$ trong thời gian $2^n$, với $n \geq 2$. Với một từ $x$ có $10$ chữ cái, từ đã chèn thêm ký hiệu là $x \, 0 \, 1^{1024}$, có $1035$ chữ cái. Máy $N$ mất không quá $1024$ bước trên $x$, nên thời gian của nó là tuyến tính theo độ dài sau khi chèn. Một máy tất định cho $A'$ mất $m^3$ bước cho ta một máy cho $A$ mất khoảng $1035^3 \approx 1.1 \cdot 10^9$ bước trên $x$, và nói chung mất khoảng $8^n$ bước.
:::

Vậy nếu $\mathrm{EXP} \neq \mathrm{NEXP}$, thì $\mathrm{P} \neq \mathrm{NP}$: sự khác nhau thì đi xuống. Chứng minh không dùng được theo chiều ngược lại, vì ta không thể làm một từ ngắn đi. Chương 2 trả lời câu hỏi: một đẳng thức với các cận lớn cho biết gì về những tập trong $\mathrm{NP}$ có ít từ.

Phần 2 bắt đầu từ số mũ $2$ chứ không phải từ $1$, vì $\mathrm{DTIME}(n) \neq \mathrm{NTIME}(n)$ với các máy của chương này. W. J. Paul, N. Pippenger, E. Szemerédi và W. T. Trotter chứng minh điều này năm 1983 [@paul1983]. Chúng tôi không chứng minh nó ở đây. Phương pháp của họ không áp dụng được cho $n^2$.

## Các lớp cho tới lúc này

@fig:tihi-classes cho thấy những gì ta đã có.

::: figure fig:tihi-classes {fig=d14-tihi-classes width=0.95}
Các lớp của chương này. Một đường nối từ một lớp lên một lớp khác có nghĩa là lớp dưới nằm trong lớp trên. Các đường đậm là những quan hệ bao hàm đã biết là thực sự. Với các đường mảnh, ta chưa biết điều này. Các cung nét đứt cũng chỉ những quan hệ bao hàm thực sự, mỗi cung đi qua hai bậc.
:::

Các định lý phân cấp tách các lớp cùng loại với các cận khác nhau. Định lý năm 1983 tách hai loại máy ở cùng một cận. Vào ngày 24 tháng 12 năm 2026, mọi câu hỏi sau đây vẫn còn mở:

- Có phải $\mathrm{P} = \mathrm{NP}$ không?
- Có phải $\mathrm{NP} = \mathrm{EXP}$ không?
- Có phải $\mathrm{EXP} = \mathrm{NEXP}$ không?

Vì $\mathrm{P} \subseteq \mathrm{NP} \subseteq \mathrm{EXP}$ và $\mathrm{P} \neq \mathrm{EXP}$, ít nhất một trong hai câu trả lời đầu tiên là không. Vì $\mathrm{NP} \neq \mathrm{NEXP}$, câu trả lời thứ hai và câu trả lời thứ ba không thể cùng là có. Khẳng định $\mathrm{NP} \neq \mathrm{E}$ dễ chứng minh, nhưng vào ngày 24 tháng 12 năm 2026 vẫn chưa biết trong hai lớp này có lớp nào nằm trong lớp kia hay không (@exr:tihi-np-e).

::: check chk:tihi-padding
1. Một tập $A$ thuộc $\mathrm{NTIME}(n^6)$. Chứng minh của Phần 2 thêm bao nhiêu chữ số một vào một từ có độ dài $10$, với $T(n) = n^6$?
2. Giả sử $\mathrm{P} = \mathrm{NP}$. Chỉ ra rằng $\mathrm{NP} \neq \mathrm{EXP}$.
3. Vì sao ta không thể chứng minh theo cùng cách rằng $\mathrm{EXP} = \mathrm{NEXP}$ kéo theo $\mathrm{P} = \mathrm{NP}$?
:::
