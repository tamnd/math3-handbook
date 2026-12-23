---
title: Định lý s-m-n
source: content/F5-computability/06-halting-problem/03-halt-smn.md
source_hash: "71bb5cd9"
translator: agent
reviewed_by: ""
---

Chương trình phổ dụng nhận một chương trình làm đầu vào. **Định lý s-m-n** đi theo chiều ngược lại: nó cố định một số đầu vào của một chương trình và trả về một chương trình mới, được tính từ chương trình cũ. Cùng nhau, hai kết quả này cho phép dựng các chương trình từ những chương trình khác bằng cách tính toán trên số của chúng. Đây là công cụ đứng sau mọi phép quy dẫn trong phần còn lại của tập sách.

::: theorem thm:halt-smn (Định lý s-m-n)
Với mọi $m, n \ge 1$, có một hàm đệ quy nguyên thủy $s^m_n \colon \mathbb{N}^{m + 1} \to \mathbb{N}$ sao cho với mọi $e$, mọi $a \in \mathbb{N}^m$ và mọi $y \in \mathbb{N}^n$,
$$ \varphi^{(n)}_{s^m_n(e, a)}(y) \simeq \varphi^{(m + n)}_e(a, y). $$ {#eq:halt-smn}
:::

::: lean thm:halt-smn
:::

Chương trình $P_{s^m_n(e, a)}$ là $P_e$ với $m$ đầu vào đầu tiên được cố định bằng $a$. Nó được dựng gồm ba phần.

::: algorithm alg:halt-smn (Cố định các đầu vào đầu tiên)
1. đầu vào: một chương trình $P$ có $p$ lệnh, $n$, và $a_1, \dots, a_m$
2. $z \leftarrow$ số lớn hơn một đơn vị so với số lớn nhất trong $m + n$ và các thanh ghi mà $P$ nêu tên; $Q \leftarrow$ chương trình rỗng
3. với $i = n, n - 1, \dots, 1$: với $s$ là độ dài của $Q$ cộng một, nối thêm $\mathrm{dec}(i, s + 3)$, $\mathrm{inc}(i + m)$, $\mathrm{dec}(z, s)$
4. với $j = 1, \dots, m$: nối thêm $a_j$ bản sao của $\mathrm{inc}(j)$
5. $h \leftarrow$ độ dài của $Q$; nối thêm các lệnh của $P$, với mỗi đích nhảy $k \ge 1$ của một lệnh $\mathrm{dec}$ được thay bằng $k + h$
6. trả về $Q$
:::

Khối của bước 3 chuyển $R_i$ sang $R_{i + m}$: phép thử $\mathrm{dec}(i, s + 3)$ lấy đi một đơn vị hoặc rời khỏi khối, và $\mathrm{dec}(z, s)$ là “đi tới $s$”, vì không có gì làm tăng $R_z$. Các khối chạy từ $i = n$ trở xuống, nên $R_{i + m}$ rỗng khi $R_i$ chuyển vào đó. Bước 4 viết $a$ vào $R_1, \dots, R_m$, và bước 5 chạy $P$, với các bước nhảy của nó được dời đi một khoảng bằng độ dài $h$ của phần tiền tố. Một bước nhảy tới $0$ vẫn ở $0$ và một bước nhảy vượt quá cuối $P$ vẫn vượt quá cuối $Q$, nên $Q$ dừng đúng ở chỗ $P$ dừng. Hàm Go `Smn` dựng $Q$.

@fig:halt-smn cho thấy Add với đầu vào đầu tiên được cố định bằng $2$. Các phép kiểm thử của gói kiểm tra @eq:halt-smn cho Add, Mult, Monus và Rem, và cho mọi $e < 5000$ với $(m, n) = (2, 1)$ và $(1, 2)$ trên các đầu vào tới $2$.

::: figure fig:halt-smn {fig=f5-halt-smn width=1.0}
Bên trái, chương trình Add. Bên phải, $s^1_1(e_{\mathrm{Add}}, 2)$: một khối chuyển $R_1$ sang $R_2$ với $R_4$ là một thanh ghi rỗng, hai lệnh $\mathrm{inc}(1)$, và Add với mọi bước nhảy được dời đi $5$. Các mũi tên đánh dấu các bước nhảy. Trên đầu vào $y$, nó tính $2 + y$.
:::

::: proof (của @thm:halt-smn)
Theo lập luận ở trên, chương trình $Q$ của @alg:halt-smn trên đầu vào $y$ tới lệnh $h + 1$ với $a$ trong $R_1, \dots, R_m$, $y$ trong $R_{m + 1}, \dots, R_{m + n}$ và mọi thanh ghi khác bằng $0$. Từ đó nó chạy như $P_e$ chạy trên $(a, y)$, nên nó tính $\varphi^{(m + n)}_e(a, y)$. Gọi $s^m_n(e, a)$ là số của $Q$ với $P = P_e$.

Còn phải thấy rằng $s^m_n$ đệ quy nguyên thủy. Theo @prop:prec-coding, $z$ là một giá trị lớn nhất bị chặn trên các phần tử của $e$, như trong @thm:murec-step-primitive. Số của lệnh thứ $\ell$ của $Q$ được cho bởi các trường hợp đệ quy nguyên thủy theo $\ell$. Nó là một hàm đệ quy nguyên thủy của $\ell$, $m$, $n$ và $z$ ở bước 3, là $2j + 1$ ở bước 4, và ở bước 5 là phần tử $\operatorname{entry}(e, \ell - h)$ với đích nhảy được dời đi. Số của $Q$ khi đó được dựng bằng một phép đệ quy từ lệnh cuối cùng trong $3n + \sum a_j + \operatorname{lh}(e)$ lệnh của nó ngược về lệnh đầu tiên (@thm:prec-closure).
:::

Mathlib có trường hợp $m = n = 1$ cho các mã của nó, với các cặp thay cho nhiều đầu vào. `Nat.Partrec.Code.curry c n` là một mã mà hàm của nó gửi $x$ tới giá trị của `c` trên cặp `Nat.pair n x`, và `Nat.Partrec.Code.smn` phát biểu rằng một hàm tính được `f` nào đó làm điều này cho mọi mã.

Định lý được dùng theo một khuôn mẫu, lặp đi lặp lại. Để chứng minh rằng một hàm $g(a)$ cho ra số chương trình là tính được, hãy viết ra một chương trình $m + n$ đầu vào mà, trên $(a, y)$, làm điều mà $P_{g(a)}$ cần làm trên $y$; gọi $e$ là số của nó; khi đó $g(a) = s^m_n(e, a)$. Ví dụ, nếu $P_e$ trên $(a, y)$ chạy $\Phi(a, a)$ rồi cho đầu ra $0$, thì $P_{g(a)}$ với $g(a) = s^1_1(e, a)$ dừng trên mọi $y$ nếu $\varphi_a(a) \downarrow$, và không dừng trên $y$ nào trong trường hợp ngược lại. Chương 7 dựng các phép quy dẫn của nó theo cách này.

::: check chk:halt-smn
1. Hãy viết chương trình $s^1_1(e_{\mathrm{Add}}, 0)$. Nó có bao nhiêu lệnh?
2. Vì sao các khối của bước 3 chạy từ $i = n$ xuống $1$? Hãy tìm một đầu vào mà trên đó thứ tự $i = 1, \dots, n$ cho kết quả sai, với $m = 1$ và $n = 2$.
3. Cho $P_e$ tính $x \cdot y$. $s^1_1(e, 3)$ tính hàm nào?
:::
