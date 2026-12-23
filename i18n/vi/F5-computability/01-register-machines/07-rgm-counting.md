---
title: Nhiều hàm hơn chương trình
source: content/F5-computability/01-register-machines/07-rgm-counting.md
source_hash: "4a132614"
translator: agent
reviewed_by: ""
---

Một chương trình là một danh sách hữu hạn các lệnh, và một lệnh được cho bởi nhiều nhất hai số. Vậy các chương trình có thể được liệt kê, mỗi chương trình ứng với một số tự nhiên, trong khi các hàm từ $\mathbb{N}$ tới $\mathbb{N}$ thì không. Mục này đánh số các chương trình và rút ra hệ quả: phần lớn các hàm không tính được, và một lập luận đường chéo chỉ ra một hàm như vậy.

## Đánh số các chương trình

Gán cho mỗi lệnh một số:
$$ \#\mathrm{halt} = 0, \qquad \#\mathrm{inc}(r) = 2r + 1, \qquad \#\mathrm{dec}(r, k) = 2\pi(r, k) + 2. $$
Mọi số là số của đúng một lệnh: $0$ là halt, một số lẻ $2r + 1$ là $\mathrm{inc}(r)$, và một số chẵn $c \ge 2$ là $\mathrm{dec}(\pi_1(\tfrac{c - 2}{2}), \pi_2(\tfrac{c - 2}{2}))$, vì $\pi$ là một song ánh. Số của chương trình $I_1, \dots, I_n$ là mã $\operatorname{code}(\# I_1, \dots, \# I_n)$ của @thm:rgm-sequence-coding.

::: proposition prop:rgm-numbering (Đánh số các chương trình) {lean="none: chứng minh cần phép mã hóa dãy, mà thư viện này chưa phát biểu"}
Mọi số tự nhiên $e$ là số của đúng một chương trình, viết là $P_e$. Các ánh xạ $e \mapsto P_e$ và $P \mapsto$ (số của nó) được cho bởi các thuật toán.
:::

::: proof
Ánh xạ từ các chương trình tới các số là hợp của hai song ánh: từ các danh sách lệnh tới các danh sách số, bởi $\#$, và từ các danh sách số tới các số, bởi $\operatorname{code}$. Cả hai được tính bởi các thuật toán của @sec:rgm-coding, và các ánh xạ ngược của chúng cũng vậy.
:::

Ta viết $\varphi^{(k)}_e$ cho hàm bộ phận $k$ đối số $\varphi^{(k)}_{P_e}$ được tính bởi $P_e$, và $\varphi_e$ cho $\varphi^{(1)}_e$. Số $e$ là một *chỉ số* của $\varphi_e$. Các chương trình đầu tiên đều ngắn. $P_0$ là chương trình rỗng, $P_1$ là $\mathrm{halt}$, và $P_2$ là $\mathrm{inc}(0)$, chương trình tính hằng $1$. $P_{22}$ là $\mathrm{dec}(0, 1)$, chương trình Loop, và $P_{24}$ là $\mathrm{dec}(1, 0), \mathrm{inc}(0)$, chương trình tính dấu của $x$: $0$ với $x = 0$ và $1$ với $x > 0$. Các hàm `ProgramOf` và `ProgramCode` của gói tính hai ánh xạ đó.

## Phần lớn các hàm không tính được

::: theorem thm:rgm-uncomputable-exists (Tồn tại hàm không tính được)
1. Có đếm được hàm tính được $\mathbb{N} \rightharpoonup \mathbb{N}$, và có không đếm được hàm $\mathbb{N} \to \{ 0, 1 \}$. Vậy có một hàm $\mathbb{N} \to \{ 0, 1 \}$ không tính được, và có một tập con của $\mathbb{N}$ không quyết định được.
2. Hàm $d \colon \mathbb{N} \to \{ 0, 1 \}$ cho bởi
$$ d(e) = \begin{cases} 1 & \text{nếu } \varphi_e(e) \downarrow \text{ và } \varphi_e(e) = 0, \\ 0 & \text{trong trường hợp ngược lại} \end{cases} $$
là toàn phần và không tính được. Vậy tập $D = \{ e : \varphi_e(e) \downarrow \text{ và } \varphi_e(e) = 0 \}$, với $\chi_D = d$, không quyết định được.
:::

::: proof
1. Mọi hàm tính được một đối số đều là $\varphi_e$ với một $e$ nào đó, nên $e \mapsto \varphi_e$ ánh xạ $\mathbb{N}$ lên các hàm tính được, và do đó các hàm này đếm được. Các hàm $\mathbb{N} \to \{ 0, 1 \}$ là các hàm chỉ thị của các tập con của $\mathbb{N}$, và theo @thm:cantor-diagonal có không đếm được hàm như vậy. Một tập đếm được không thể chứa một tập không đếm được, nên có những hàm trong số này không tính được.
2. Hàm $d$ là toàn phần, vì mỗi trường hợp cho một giá trị. Cho $e$ là một số bất kỳ. Nếu $\varphi_e(e)$ xác định và bằng $0$ thì $d(e) = 1 \neq \varphi_e(e)$. Ngược lại $d(e) = 0$, trong khi $\varphi_e(e)$ không xác định hoặc khác $0$. Trong cả hai trường hợp, $d$ và $\varphi_e$ khác nhau tại $e$, nên $d \neq \varphi_e$. Vì $e$ là một số bất kỳ, $d$ không tính được.
:::

::: lean thm:rgm-uncomputable-exists
:::

Chứng minh của phần 2 là lập luận đường chéo của Cantor trong F1, chạy trên danh sách $\varphi_0, \varphi_1, \varphi_2, \dots$ các hàm tính được. @fig:rgm-counting cho thấy các hàng đầu tiên của nó. Giá trị $d(e)$ được đọc từ ô đường chéo của hàng $e$ rồi được thay đổi, để $d$ khác hàng $e$ ở cột $e$.

::: figure fig:rgm-counting {fig=f5-rgm-counting width=1.0}
Các chương trình $P_e$ với $e = 0, \dots, 9$, $22$ và $24$, với các đầu ra của chúng trên các đầu vào $0$ tới $3$ và trên chính $e$; một mũi tên hướng lên có nghĩa là lần chạy không bao giờ dừng. Hàm đường chéo $d$ cho $1$ ở những nơi $\varphi_e(e) = 0$ và $0$ ở những nơi khác, nên $d$ khác hàm của hàng $e$ tại đầu vào $e$, ô được tô bóng.
:::

Vì sao một chương trình không thể tính $d$ bằng cách chạy $P_e$ trên $e$? Nó có thể bắt đầu lần chạy, và nếu lần chạy dừng thì nó có thể đọc ra câu trả lời. Nếu lần chạy không dừng, chương trình chờ mãi và không bao giờ trả lời $0$. Để tính $d$, ta cần biết trước lần chạy có dừng hay không. Chương 6 chứng minh rằng không chương trình nào biết điều này: tập các $e$ mà $P_e$ dừng trên $e$ cũng không quyết định được. Hình vẽ có thể quyết định mười hai hàng của nó vì mỗi lần chạy không dừng ở đó đều lặp lại một cấu hình, và chương trình của hình vẽ phát hiện được điều này. @sec:rgm-computable đã chỉ ra rằng phép thử này không dùng được cho mọi lần chạy.

Phần 1 nói nhiều hơn phần 2: các hàm tính được là một phần đếm được của một tập không đếm được, nên theo nghĩa lực lượng thì hầu như không hàm nào tính được. Nhưng phần 1 không chỉ ra hàm nào, còn phần 2 thì có. Các hàm mà các nhà toán học gặp, như các tổng, các tích và các số nguyên tố của chương này, là tính được vì chúng được định nghĩa bằng các quy tắc. Các Chương 6 và 7 tìm ra các hàm không tính được trong số các câu hỏi tự nhiên, như một chương trình có dừng hay không, hay hai chương trình có tính cùng một hàm hay không.

::: check chk:rgm-counting
1. Những lệnh nào có các số $3$, $4$ và $8$?
2. $P_3$ và $P_4$ là gì? Chúng tính những hàm một đối số nào?
3. Vì sao chứng minh của phần 2 không chỉ ra rằng hàm $e \mapsto \varphi_e(e) + 1$ không tính được? Hàm đó không xác định ở đâu?
:::
