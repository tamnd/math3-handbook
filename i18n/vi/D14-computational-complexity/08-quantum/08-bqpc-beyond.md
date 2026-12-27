---
title: "Vượt ra ngoài hệ phân cấp?"
source: content/D14-computational-complexity/08-quantum/08-bqpc-beyond.md
source_hash: "cf9d969e"
translator: agent
reviewed_by: ""
---

## Phân tích ra thừa số

Nhắc lại tập $\mathrm{FACTOR}$ gồm các cặp $\langle N, d \rangle$ các số viết ở hệ nhị phân sao cho $N$ có một ước $e$ với $1 < e \leq d$. Tập này thuộc $\mathrm{NP} \cap \mathrm{coNP}$ (@prop:npcr-factoring).

::: theorem thm:bqpc-shor (Shor, chỉ phát biểu) {lean="none: Mathlib chưa có mạch lượng tử; được phát biểu mà không chứng minh"}
$\mathrm{FACTOR} \in \mathrm{BQP}$.
:::

Bài báo của P. W. Shor [@shor1997] cho một thuật toán lượng tử có sai số nhỏ, tìm ra các thừa số của một số có $n$ chữ số nhị phân trong thời gian đa thức theo $n$. Giống thuật toán Simon, nó tìm ra một chu kỳ ẩn từ một hàm nhận các giá trị bằng nhau tại những khoảng cách bằng nhau. Chứng minh thuộc về C38 Tính toán lượng tử. Trong một bản thảo ngày 25 tháng 9 năm 2026 chưa qua phản biện, OpenAI khẳng định có các mạch cỡ đa thức trên một tập hữu hạn cố định các cổng tìm ra mọi thừa số với xác suất $1$ [@openai2026au]. Không chứng minh nào trong cuốn sách này dùng định lý này hay khẳng định này.

## Tương quan Fourier của hai hàm

Với bài toán Simon, một máy $\mathrm{NP}$ có thể đoán hai từ có cùng giá trị. Ta muốn một bài toán mà ở đó cả các phép đoán cũng không giúp được. Cho $f, g : \{0, 1\}^n \to \{1, -1\}$ là hai hàm. [[forrelation|**Tương quan Fourier**]] (forrelation) của chúng là số
$$ \Phi(f, g) = 2^{-3n/2} \sum_{x, y \in \{0, 1\}^n} f(x) \, (-1)^{x \cdot y} \, g(y) . $$ {#eq:bqpc-forrelation}
Số này so sánh $g$ với hàm mà ta có từ $f$ bằng các cổng Hadamard trên mọi qubit. Tổng có $4^n$ số hạng.

::: proposition prop:bqpc-forrelation (Tương quan Fourier với hai câu hỏi) {lean="none: Mathlib chưa có mạch lượng tử"}
Cho $n \geq 1$.

1. $-1 \leq \Phi(f, g) \leq 1$ với mọi $f$ và $g$.
2. Có một mạch trên $n + 1$ qubit hỏi một câu hỏi đổi dấu có điều khiển đến $f$ và một câu đến $g$. Các cổng khác của nó là $n + 2$ cổng Hadamard và $n$ cổng Hadamard có điều khiển. Mạch bắt đầu với $\lvert 0^{n+1} \rangle$, và phép đo qubit điều khiển cho $0$ với xác suất $\frac12 (1 + \Phi(f, g))$.
:::

Ở đây một câu hỏi đổi dấu đến $f$ nhân $\lvert x \rangle$ với $f(x)$, và một cổng được điều khiển bởi chữ cái $c$ của một qubit chỉ tác động lên các từ có giá trị này của $c$. Cổng Hadamard có điều khiển là một cổng trực giao nữa, mà các cổng Hadamard và Toffoli chỉ xấp xỉ được (@thm:bqpc-shi).

::: proof
Đặt $\lvert F \rangle = 2^{-n/2} \sum_x f(x) \lvert x \rangle$ và $\lvert G \rangle = 2^{-n/2} \sum_y g(y) \lvert y \rangle$. Đây là các trạng thái. Gọi $\lvert \widehat F \rangle$ là trạng thái ta có từ $\lvert F \rangle$ bằng $H$ trên mỗi qubit trong $n$ qubit. Theo @eq:bqpc-hadamard-all,
$$ \lvert \widehat F \rangle \cdot \lvert G \rangle = 2^{-n/2} \cdot 2^{-n/2} \cdot 2^{-n/2} \sum_{x, y} f(x) (-1)^{x \cdot y} g(y) = \Phi(f, g) . $$
Bây giờ Phần 1 là bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz).

Với Phần 2, cho qubit thứ nhất là qubit điều khiển. Sau $H$ trên cả $n + 1$ qubit, cả hai nửa của vectơ đều đều. Với chữ cái điều khiển $0$, mạch hỏi $f$ và áp dụng $H$ cho mỗi qubit trong $n$ qubit kia. Với chữ cái điều khiển $1$, nó hỏi $g$. Bây giờ trạng thái là
$$ \tfrac{1}{\sqrt2} \bigl( \lvert 0 \rangle \lvert \widehat F \rangle + \lvert 1 \rangle \lvert G \rangle \bigr) . $$
Sau một cổng Hadamard cuối cùng trên qubit điều khiển, phần có chữ cái điều khiển $0$ là $\lvert 0 \rangle \, \frac12 ( \lvert \widehat F \rangle + \lvert G \rangle )$. Bình phương độ dài của nó là $\frac14 (1 + 1 + 2 \Phi(f, g))$.
:::

::: example ex:bqpc-forrelation (Hai bit)
Cho $n = 2$ và $f(x) = (-1)^{x_1 x_2}$, vậy $f$ có các giá trị $1, 1, 1, -1$. $16$ số hạng của tổng cho $\Phi(f, f)$ có tổng là $8$, nên $\Phi(f, f) = 1$, và kết quả là $0$ với xác suất $1$. Với hàm hằng $g = 1$, tổng là $4$, và $\Phi(f, g) = \frac12$. Kết quả là $0$ với xác suất $\frac34$.
:::

Vậy $k$ vòng, với một $k$ cố định, tách các cặp có $\Phi(f, g) \geq \frac35$ khỏi các cặp có $|\Phi(f, g)| \leq \frac{1}{100}$. Trong trường hợp thứ nhất, xác suất của kết quả $0$ ít nhất là $0.8$, và trong trường hợp thứ hai, không quá $0.505$. S. Aaronson và A. Ambainis đã chứng minh rằng một thuật toán ngẫu nhiên cần ít nhất $c \, \frac{\sqrt N}{\log N}$ câu hỏi cho việc này, với $N = 2^n$ và một hằng số $c > 0$ [@aaronsonambainis2018, Định lý 1].

## Một lời sấm nằm ngoài hệ phân cấp

::: theorem thm:bqpc-raz-tal (Raz và Tal, chỉ phát biểu) {lean="none: Mathlib chưa có hệ phân cấp đa thức và chưa có mạch lượng tử; được phát biểu mà không chứng minh"}
Có một tập $A$ với $\mathrm{BQP}^A \not\subseteq \mathrm{PH}^A$.
:::

Ở đây $\mathrm{PH}^A$ là hợp của các mức với lời sấm $A$. R. Raz và A. Tal [@raztal2022] cho một cách chọn ngẫu nhiên các đầu vào mà một thuật toán lượng tử phân biệt được với các đầu vào có phân phối đều, bằng một câu hỏi và với một lợi thế cỡ $\frac{1}{\log N}$. Các mạch Boole có độ sâu hằng số và cỡ tựa đa thức không làm được điều này. Năm 2010, S. Aaronson đã chỉ ra rằng một lời sấm như vậy suy ra từ một giả thuyết về các mạch có độ sâu hằng số [@aaronson2010]. Định lý không nói rằng $\mathrm{BQP} \not\subseteq \mathrm{PH}$ khi không có lời sấm.

## Những gì ta đã chứng minh

@fig:bqpc-classes cho thấy các bao hàm mà cuốn sách này chứng minh.

::: figure fig:bqpc-classes {fig=d14-bqpc-classes width=0.75}
Lớp $\mathrm{BQP}$ giữa các lớp của cuốn sách này. Một đường đi từ một lớp lên một lớp lớn hơn. Mỗi bao hàm có một chứng minh trong các Chương 1 đến 8.
:::

Với $\mathrm{P} \subseteq \mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{PP} \subseteq \mathrm{PSPACE}$, một chứng minh của $\mathrm{BPP} \neq \mathrm{BQP}$ cũng sẽ chứng minh $\mathrm{P} \neq \mathrm{PSPACE}$. Một mệnh đề *đúng với mọi lời sấm* nếu nó vẫn đúng khi mọi lớp của nó nhận cùng một lời sấm $A$, với mỗi $A$.

1. $\mathrm{BQP} \subseteq \mathrm{BPP}$ không đúng với mọi lời sấm (@cor:bqpc-simon-oracle).
2. $\mathrm{NP} \subseteq \mathrm{BQP}$ không đúng với mọi lời sấm (@cor:bqpc-np-oracle).
3. $\mathrm{BQP} \subseteq \mathrm{PH}$ không đúng với mọi lời sấm, theo @thm:bqpc-raz-tal, là định lý chỉ được phát biểu.
4. Các mệnh đề ngược lại $\mathrm{BQP} \not\subseteq \mathrm{BPP}$ và $\mathrm{NP} \not\subseteq \mathrm{BQP}$ không đúng với mọi lời sấm. Lấy $A = \mathrm{TQBF}$. Theo @thm:phie-baker-gill-solovay, $\mathrm{P}^A = \mathrm{NP}^A = \mathrm{PSPACE}$. Một máy trong không gian đa thức có thể đi qua mọi đồng xu của một máy $\mathrm{PP}$ và quyết định các câu hỏi của máy đó đến $\mathrm{TQBF}$. Vậy $\mathrm{BQP}^A \subseteq \mathrm{PP}^A \subseteq \mathrm{PSPACE} = \mathrm{P}^A$, và mọi lớp này bằng nhau.

::: check chk:bqpc-beyond
1. Cho $n = 1$, $f = (1, 1)$ và $g = (1, -1)$, là các giá trị tại $0$ và $1$. Tính $\Phi(f, g)$ và xác suất của kết quả $0$.
2. Một máy $\mathrm{NP}$ có lời sấm cho $f$ chỉ ra như thế nào rằng từ ẩn trong bài toán Simon không phải là $0^n$?
3. Trong mệnh đề 4, vì sao $\mathrm{P}^A \subseteq \mathrm{BQP}^A$ với $A = \mathrm{TQBF}$?
:::
