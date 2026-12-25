---
title: "Sau Kummer"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/10-cyfd-after.md
source_hash: "a7d3b20e"
translator: agent
reviewed_by: ""
---

Công trình của Kummer để lại những câu hỏi mà các nhà toán học sau này trả lời bằng những công cụ mạnh hơn. Mục cuối này mô tả bốn câu trả lời. Không gì ở đây được chứng minh, và không gì trong các chương sau phụ thuộc vào nó.

## Các hệ thức giữa các lớp iđêan

Cho $\mathfrak{p}$ là một nguyên tố của $\mathbb{Q}(\zeta_n)$ không chứa $n$. Với các đặc trưng cấp $n$ của trường thặng dư, ta định nghĩa các tổng Jacobi theo cùng cách. Các nhân tử nguyên tố của chúng chỉ là các liên hợp của $\mathfrak{p}$. Vậy mỗi tổng Jacobi cho một tích các liên hợp $\sigma_a(\mathfrak{p})$ là iđêan chính. Với $n = 3$, đây là @prop:cyfd-jacobi-prime. Stickelberger tìm ra quy tắc tổng quát [@stickelberger1890]. Ta phát biểu nó cho một số mũ nguyên tố.

::: theorem thm:cyfd-stickelberger (Stickelberger 1890) {lean="none: định lý Stickelberger cần sự phân tích các tổng Gauss trong trường các căn bậc p và bậc q của đơn vị, mà Mathlib không có"}
Cho $p$ là một số nguyên tố lẻ, và cho $\mathfrak{a}$ là một iđêan khác không của $\mathbb{Z}[\zeta_p]$. Với mọi số nguyên $b$ có $p \nmid b$, $b \geq 2$, iđêan
$$ \prod_{a=1}^{p-1}\sigma_a^{-1}(\mathfrak{a})^{\left\lfloor \frac{ab}{p} \right\rfloor} $$ {#eq:cyfd-stickelberger}
là iđêan chính.
:::

Khẳng định chính của **định lý Stickelberger** là cách phân tích các tổng Gauss, và @eq:cyfd-stickelberger là một hệ quả. Định lý này khác với @thm:nrmd-stickelberger về các biệt thức. Giá trị của nó là nó đúng với mọi iđêan và mọi $p$, mà không cần biết nhóm lớp.

::: example ex:cyfd-stickelberger (Hệ thức với $b = 2$)
Với $b = 2$, số mũ $\lfloor 2a/p \rfloor$ là $0$ với $a < p/2$ và $1$ với $a > p/2$. Với $p = 23$, cho $\mathfrak{P}$ là một nguyên tố trên $2$. Nhóm phân rã của nó là nhóm $H$ các bình phương modulo $23$. Trong các số $12, \dots, 22$ có $4$ bình phương, là $12$, $13$, $16$ và $18$, và $7$ số không phải bình phương. Vậy định lý nói rằng $\mathfrak{P}^4\bar{\mathfrak{P}}^7$ là iđêan chính. Vì $\mathfrak{P}\bar{\mathfrak{P}} = (2)$, điều này nói rằng $\bar{\mathfrak{P}}^3$ là iđêan chính. Đây là cấp $3$ của @prop:cyfd-twenty-three.
:::

## Những nhóm lớp nào không chính quy

Tiêu chuẩn Kummer nói rằng $p$ không chính quy nếu một $B_k$ nào đó có tử số chia hết cho $p$. Chỉ số $k$ chứa nhiều thông tin hơn. Nhóm Galois $(\mathbb{Z}/p\mathbb{Z})^\times$ tác động lên các lớp iđêan có cấp $1$ hoặc $p$. Nhóm các lớp này là một không gian vectơ trên $\mathbb{F}_p$, và nó tách thành các phần $C_i$, mà trên đó $\sigma_a$ là phép nhân với $a^i$. Ở đây $i$ được lấy modulo $p - 1$.

::: theorem thm:cyfd-herbrand-ribet (Herbrand 1932, Ribet 1976) {lean="none: định lý Herbrand và Ribet cần các biểu diễn Galois gắn với các dạng modular, mà Mathlib không có"}
Cho $k$ chẵn với $2 \leq k \leq p - 3$. Khi đó $C_{p-k} \neq 0$ khi và chỉ khi $p$ chia hết tử số của $B_k$.
:::

Herbrand chứng minh rằng $C_{p-k} \neq 0$ kéo theo tính chia hết [@herbrand1932]. Ribet chứng minh chiều ngược lại [@ribet1976]. Ông dùng các dạng modular để dựng một mở rộng không phân nhánh của $\mathbb{Q}(\zeta_p)$. Với $p = 37$, ta có $k = 32$, nên có một lớp cấp $37$ mà trên đó $\sigma_a$ tác động như phép nhân với $a^5$. Định lý được phát biểu mà không chứng minh.

## Phương trình Catalan

Các số $8 = 2^3$ và $9 = 3^2$ là các lũy thừa hơn kém nhau $1$. Catalan phỏng đoán rằng không có cặp nào khác [@catalan1844].

::: theorem thm:cyfd-mihailescu (Mihailescu 2004) {lean="none: Mathlib không có định lý Mihailescu, định lý chứng minh giả thuyết Catalan"}
Nghiệm duy nhất của $x^m - y^n = 1$ trong các số nguyên $x, y > 0$ và $m, n > 1$ là $3^2 - 2^3 = 1$.
:::

Chứng minh làm việc với các trường chia đường tròn [@mihailescu2004]. Như với phương trình Fermat, ta phân tích thành nhân tử. Với một số nguyên tố lẻ $p$, phương trình $x^p - 1 = y^q$ cho các nhân tử $x - \zeta_p^i$. Ý tưởng mới là dùng các hệ thức như @eq:cyfd-stickelberger. Chúng cho các iđêan chính mà không cần giả thiết về nhóm lớp, nên không cần điều kiện chính quy nào. Ta phát biểu định lý mà không chứng minh.

## Định lý lớn Fermat

Với các số mũ không chính quy, các phương pháp giống của Kummer giải quyết định lý cho từng số mũ một, với khối lượng tính toán ngày càng lớn. Không chứng minh nào cho mọi số mũ đến từ đó. Chứng minh tổng quát là của Wiles, với một phần của Taylor và Wiles [@wiles1995; @taylorwiles1995]. Nó không dùng cách phân tích @eq:cyfd-factor. Nó chứng tỏ rằng một nghiệm với $p \geq 5$ sẽ cho một đường cong eliptic không thể tồn tại. T4 có một phác thảo. Bảng sau cho thấy bộ sách này chứng minh phần nào của định lý.

| Số mũ | Khẳng định | Tình trạng ở đây |
|---|---|---|
| $4$ | không có nghiệm với $xyz \neq 0$ | được chứng minh trong T1 |
| $3$ | không có nghiệm với $xyz \neq 0$ | @thm:cyfd-three, được chứng minh |
| $p$ chính quy | không có nghiệm với $p \nmid xyz$ | @thm:cyfd-first-case, được chứng minh |
| $p$ chính quy | không có nghiệm với $xyz \neq 0$ | @thm:cyfd-regular-flt, được phát biểu |
| mọi $n \geq 3$ | không có nghiệm với $xyz \neq 0$ | được phát biểu |

Lý thuyết các trường chia đường tròn không kết thúc với chứng minh này. Các nhóm lớp của các trường $\mathbb{Q}(\zeta_{p^k})$ với $k = 1, 2, 3, \dots$ tuân theo những quy luật chung, và cuốn sách của Washington là một nhập môn về chúng [@washington1997].

::: check chk:cyfd-after
1. Viết iđêan của @thm:cyfd-stickelberger với $p = 5$ và $b = 2$.
2. Với $p = 3$ và $b = 2$, định lý nói iđêan nào là iđêan chính?
3. Theo @thm:cyfd-herbrand-ribet, những nhóm lớp $C_i$ nào khác $0$ với $p = 157$?
:::
