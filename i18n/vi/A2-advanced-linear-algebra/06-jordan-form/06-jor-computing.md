---
title: Tính dạng Jordan
source: content/A2-advanced-linear-algebra/06-jordan-form/06-jor-computing.md
source_hash: "168d396d"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{Q}$, @alg:jor-structure tính dạng Jordan một cách chính xác: các trị riêng được tìm bằng cách phân tích $\chi_A$ thành nhân tử, và mỗi hạng đều chính xác. Với dấu phẩy động, cùng kế hoạch đó thất bại. Dạng Jordan không phải là một hàm liên tục của ma trận, và một thay đổi ở chữ số cuối của một phần tử có thể làm nó thay đổi.

Lấy $A_\varepsilon = \begin{bmatrix} 0 & 1 \\ \varepsilon & 0 \end{bmatrix}$. Với $\varepsilon > 0$ các trị riêng của nó là $\pm \sqrt{\varepsilon}$, phân biệt, nên $A_\varepsilon$ chéo hóa được với dạng Jordan $\operatorname{diag}(\sqrt{\varepsilon}, -\sqrt{\varepsilon})$. Khi $\varepsilon \to 0$, dạng này dần tới ma trận không. Nhưng $A_0 = J_2(0)$ không phải là ma trận không và không đồng dạng với nó. Dạng Jordan của các $A_\varepsilon$ không dần tới dạng Jordan của $A_0$. Các trị riêng cũng di chuyển nhanh: một thay đổi cỡ $\varepsilon$ ở một phần tử làm chúng di chuyển một khoảng $\sqrt{\varepsilon}$, lớn hơn nhiều khi $\varepsilon$ nhỏ. Với một khối lớn hơn, hiệu ứng còn mạnh hơn.

::: proposition prop:jor-perturbation (Một khối Jordan bị nhiễu) {lean="none: chứng minh là một phép tính đa thức đặc trưng bằng khai triển theo cột thứ nhất, và nó dài"}
Cho $n \geq 2$, cho $\varepsilon \neq 0$, và cho $E$ là ma trận cỡ $n \times n$ có $1$ ở phần tử $(n, 1)$ và $0$ ở mọi chỗ khác. Khi đó
$$ \chi_{N_n + \varepsilon E}(x) = x^n - \varepsilon. $$
Vậy các trị riêng của $N_n + \varepsilon E$ là $n$ căn bậc $n$ phức của $\varepsilon$, và mỗi trị riêng có giá trị tuyệt đối $|\varepsilon|^{1/n}$.
:::

::: proof
Ma trận $xI - N_n - \varepsilon E$ có $x$ trên đường chéo, $-1$ ngay phía trên đường chéo, $-\varepsilon$ ở phần tử $(n, 1)$ và $0$ ở mọi chỗ khác. Khai triển định thức của nó theo cột thứ nhất. Phần tử $x$ ở vị trí $(1, 1)$ có định thức con cùng dạng nhưng không có góc, là ma trận tam giác trên với định thức $x^{n-1}$. Phần tử $-\varepsilon$ ở vị trí $(n, 1)$ có dấu $(-1)^{n+1}$, và định thức con của nó là ma trận tam giác dưới với $-1$ trên đường chéo, nên nó bằng $(-1)^{n-1}$. Định thức là $x \cdot x^{n-1} + (-\varepsilon)(-1)^{n+1}(-1)^{n-1} = x^n - \varepsilon$.
:::

Lấy $n = 10$ và $\varepsilon = 10^{-10}$. Một phần tử thay đổi $10^{-10}$, và trị riêng $0$ bội $10$ trở thành mười trị riêng phân biệt trên đường tròn $|z| = 0.1$ (@fig:jor-unstable). Ma trận bị nhiễu có các trị riêng phân biệt, nên dạng Jordan của nó là ma trận chéo, với mười khối cỡ $1$ thay cho một khối cỡ $10$.

::: figure fig:jor-unstable {fig=a2-jor-unstable width=0.85}
Các trị riêng của $N_{10} + \varepsilon E$ trong mặt phẳng phức. Với $\varepsilon = 10^{-10}$ chúng nằm trên đường tròn bán kính $0.1$, và với $\varepsilon = 10^{-5}$ trên đường tròn bán kính $10^{-1/2} \approx 0.32$. Ma trận chưa bị nhiễu $N_{10}$ có một trị riêng duy nhất là $0$.
:::

Máy tính lưu mỗi phần tử với sai số tương đối khoảng $10^{-16}$ ở độ chính xác kép. Theo mệnh đề, một trị riêng trong một khối Jordan cỡ $n$ có thể di chuyển khoảng $(10^{-16})^{1/n}$, tức là $10^{-8}$ với $n = 2$ và $0.1$ với $n = 16$. Vậy các trị riêng tính được của một ma trận có khối Jordan lớn hiện ra thành một cụm, chứ không phải một giá trị lặp lại. Ma trận $A$ của @ex:jor-four có một khối cỡ $3$ và một khối cỡ $1$, nên ba trong các trị riêng tính được của nó có thể di chuyển khoảng $(10^{-16})^{1/3} \approx 5 \cdot 10^{-6}$. Trên một máy tính, NumPy trả về giá trị $2$ và ba số khác nhau cách $2$ một khoảng $1.3 \cdot 10^{-5}$. Các số này phụ thuộc vào thư viện tính toán: trên một máy khác, khoảng cách lớn nhất là $2.2 \cdot 10^{-8}$. Các hạng tính được cũng gặp cùng rắc rối: hạng là số phần tử trụ khác không, và một phần tử trụ cỡ $10^{-12}$ có thể là một số $0$ đã bị làm tròn hoặc một số nhỏ thật sự.

::: remark rem:jor-generic (Một ma trận điển hình thì chéo hóa được)
Mệnh đề cũng cho thấy mặt bên kia. Gần mỗi ma trận phức đều có một ma trận với các trị riêng phân biệt, và một ma trận như vậy chéo hóa được (@cor:jor-complex và phần 2 của @thm:jor-existence). Vậy các ma trận chéo hóa được trù mật trong không gian các ma trận phức cỡ $n \times n$, và một ma trận có các phần tử ngẫu nhiên chéo hóa được với xác suất $1$. Dạng Jordan có ý nghĩa với các ma trận có cấu trúc, như ma trận đồng hành, ma trận của các toán tử vi phân và ma trận của các xích Markov có trị riêng lặp, chứ không phải với các ma trận ngẫu nhiên.
:::

Vì những lý do này, phần mềm tính toán số không tính dạng Jordan. Golub và Wilkinson đã nghiên cứu bài toán này vào năm 1976 [@golubwilkinson1976]. Kết luận của họ là một thuật toán số phải quyết định, với một ngưỡng dung sai, những trị riêng nào được coi là bằng nhau, và câu trả lời phụ thuộc vào ngưỡng đó. Trong thực tế các chương trình dùng hai công cụ khác. Dạng Schur của Chương 9 là một dạng tam giác đạt được bằng một phép đổi cơ sở unita, và nó ổn định với dấu phẩy động. Các giá trị kỳ dị của A1 đo một ma trận cách một ma trận có hạng thấp hơn bao xa. Dạng Jordan vẫn là công cụ đúng cho dữ liệu chính xác, và cho các chứng minh.

::: pitfall pit:jor-numerical (Một dạng Jordan tính bằng máy)
Một chương trình tính trị riêng bằng dấu phẩy động rồi làm tròn chúng để quyết định những trị riêng nào bằng nhau có thể trả về một dạng Jordan sai. Với dữ liệu vào chính xác, như một ma trận số nguyên, hãy tính bằng số học chính xác: phân tích $\chi_A$ thành nhân tử trên $\mathbb{Q}$, và tính hạng của $(A - \lambda I)^k$ trên $\mathbb{Q}$ hoặc trên trường sinh bởi $\lambda$.
:::

::: check chk:jor-computing
Cho $n = 4$ và $\varepsilon = 10^{-8}$. Tìm giá trị tuyệt đối của các trị riêng của $N_4 + \varepsilon E$, và so sánh nó với độ lớn của thay đổi đối với $N_4$.
:::
