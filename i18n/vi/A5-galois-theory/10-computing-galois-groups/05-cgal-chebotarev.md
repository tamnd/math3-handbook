---
title: Đếm các số nguyên tố
source: content/A5-galois-theory/10-computing-galois-groups/05-cgal-chebotarev.md
source_hash: "e8030d64"
translator: agent
reviewed_by: ""
---

Định lý Dedekind cho biết những kiểu chu trình nào có thể xuất hiện làm mẫu. Định lý tiếp theo, **định lý mật độ Chebotarev**, cho biết mỗi kiểu xuất hiện thường xuyên đến mức nào. Với một tập $S$ các số nguyên tố, *mật độ* của nó là giới hạn, nếu tồn tại, của tỉ lệ các số nguyên tố $p \leq X$ nằm trong $S$, khi $X \to \infty$.

::: theorem thm:cgal-chebotarev (Định lý mật độ Chebotarev) {lean="none: định lý mật độ Chebotarev không có trong Mathlib, và chứng minh của nó vượt ra ngoài tập này"}
Cho $f \in \mathbb{Z}[x]$ monic và tách được, với nhóm $G$ trên $\mathbb{Q}$, và cho $C$ là một lớp liên hợp của $G$. Khi đó các số nguyên tố $p \nmid \Delta(f)$ có lớp Frobenius là $C$ có mật độ $\lvert C\rvert / \lvert G\rvert$.
:::

Ta không chứng minh định lý này. Chứng minh của nó dùng giải tích phức, qua các hàm zeta và các hàm $L$ của các trường số, và nó nằm ngoài phạm vi của tập này. Phần ghi chú của chương đưa ra các nguồn.

Một mẫu chỉ thấy kiểu chu trình của lớp Frobenius, và một kiểu chu trình có thể chứa nhiều lớp của $G$. Cộng trên các lớp đó, ta được một dạng thô hơn. Dạng này đã suy ra từ định lý mà Frobenius chứng minh năm 1896 [@frobenius1896].

::: corollary cor:cgal-frobenius-density (Mật độ của một mẫu) {lean="none: phát biểu dựa vào định lý mật độ Chebotarev, mà Mathlib không có"}
Trong bối cảnh của @thm:cgal-chebotarev, cho $\lambda$ là một kiểu chu trình. Các số nguyên tố $p \nmid \Delta(f)$ có mẫu $\lambda$ có mật độ bằng tỉ lệ các phần tử của $G$ có kiểu chu trình $\lambda$. Đặc biệt, mọi kiểu chu trình xuất hiện trong $G$ đều xuất hiện làm mẫu với vô hạn số nguyên tố, và $f$ tách thành các nhân tử tuyến tính modulo một tập các số nguyên tố có mật độ $1/\lvert G\rvert$.
:::

::: proof
Các số nguyên tố có mẫu $\lambda$ là các số nguyên tố có lớp Frobenius là một trong các lớp $C$ của $G$ gồm các phần tử kiểu $\lambda$, theo @thm:cgal-dedekind. Mật độ của chúng là tổng các $\lvert C\rvert / \lvert G\rvert$. Một tập có mật độ dương thì vô hạn. Mẫu $1, 1, \dots, 1$ chỉ thuộc về phần tử đơn vị.
:::

## Đa thức bậc ba x³ − 2

Với $x^3 - 2$, nhóm là $S_3$, với một phần tử đơn vị, ba chuyển vị và hai 3-chu trình. Vậy hệ quả dự đoán các mẫu $1\,1\,1$, $1\,2$ và $3$ với các mật độ $1/6$, $1/2$ và $1/3$. Các số nguyên tố 2 và 3 chia hết $\Delta = -108$, và trong 9998 số nguyên tố tiếp theo, các số đếm là 1634, 5010 và 3354. @fig:cgal-chebotarev theo dõi ba tỉ lệ khi có thêm số nguyên tố.

::: figure fig:cgal-chebotarev {fig=a5-cgal-chebotarev width=0.95}
Tỉ lệ của ba mẫu của $x^3 - 2$ trong $n$ số nguyên tố đầu tiên khác 2 và 3, với $n$ đến 9998 trên thang lôgarit. Các đường nét đứt là các mật độ $1/6$, $1/2$ và $1/3$ của @cor:cgal-frobenius-density.
:::

Ở đây có thể kiểm tra định lý bằng tay, một phần. Nếu $p \equiv 2 \pmod 3$ thì 3 không chia hết $p - 1$, nên $a \mapsto a^3$ là một song ánh của $\mathbb{F}_p^\times$. Khi đó 2 có đúng một căn bậc ba, và mẫu là $1\,2$. Các số nguyên tố này có mật độ $1/2$, theo định lý Dirichlet về số nguyên tố trong cấp số cộng. Nếu $p \equiv 1 \pmod 3$, số căn bậc ba của 2 trong $\mathbb{F}_p$ là 3 hoặc 0. Định lý cho hai trường hợp này các mật độ $1/6$ và $1/3$, vì $S_3$ có một phần tử đơn vị và hai 3-chu trình. Số nguyên tố 31 có ba nghiệm, còn 7 và 13 không có nghiệm nào.

## Đa thức bậc năm x⁵ − 4x + 2

@ex:cgal-quintic-s5 đã chứng tỏ rằng $x^5 - 4x + 2$ có nhóm $S_5$. Các kiểu chu trình của $S_5$ có kích thước lớp như trong @prop:alt-class-size. Chỉ $p = 2$ và $p = 13259$ chia hết $\Delta$, nên 9998 trong 10000 số nguyên tố đầu tiên được tính.

| mẫu | $1^5$ | $1^3\,2$ | $1\,2^2$ | $1^2\,3$ | $2\,3$ | $1\,4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| số phần tử của $S_5$ | 1 | 10 | 15 | 20 | 20 | 30 | 24 |
| dự đoán, $9998 \cdot k / 120$ | 83 | 833 | 1250 | 1666 | 1666 | 2500 | 2000 |
| đếm được | 69 | 820 | 1261 | 1667 | 1692 | 2555 | 1934 |

Hình mở đầu của chương (@fig:cgal-opening) cho thấy cùng phép so sánh với 200 số nguyên tố đầu tiên. Ở đó sự khớp thô hơn, nhưng thứ tự của bảy tỉ lệ đã đúng.

Các số đếm có thể dùng làm một phỏng đoán cho $G$ khi chưa có chứng minh. Các mẫu của các kiểu lẻ, $1^3\,2$, $2\,3$ và $1\,4$, chiếm $5067$ trong $9998$ số nguyên tố, gần một nửa. Với một nhóm nằm trong $A_5$, chúng sẽ không bao giờ xuất hiện. Ở bậc 4, năm nhóm bắc cầu có tỉ lệ kiểu chu trình khác nhau, nên các lần đếm dài chỉ về một trong số chúng. Hàm `Shares` của gói trả về các tỉ lệ, và @exr:cgal-guess-from-shares so sánh các phỏng đoán với hàm `Group`.

Một phỏng đoán không phải là một chứng minh. Các nhóm khác nhau có bậc lớn hơn có thể có cùng tỉ lệ cho mọi kiểu chu trình. Ví dụ, có hai nhóm cấp 27 trong đó mọi phần tử khác $e$ có cấp 3. Khi tác động lên chính chúng bằng phép nhân trái, cả hai đều là các nhóm bắc cầu bậc 27 có cùng các tỉ lệ. Nhưng định lý Dedekind biến mỗi mẫu quan sát được thành một chứng minh rằng $G$ chứa kiểu đó. Với đủ nhiều kiểu, một bổ đề như trong @ex:cgal-quintic-s5 chứng minh rằng $G$ là toàn bộ $S_n$.

## Định lý Dirichlet như một trường hợp đặc biệt

Lấy $f = \Phi_n$, với nhóm $(\mathbb{Z}/n\mathbb{Z})^\times$ (@thm:cycl-galois-group). Nhóm này abel, nên mỗi lớp có một phần tử. Xem kỹ hơn chứng minh của @thm:cgal-dedekind, với các nghiệm của $\bar\Phi_n$ được đánh số theo rút gọn của các lũy thừa của $\zeta$, ta thấy lớp Frobenius của một số nguyên tố $q \nmid n$ là tự đẳng cấu $\zeta \mapsto \zeta^q$. Nó ứng với lớp của $q$ modulo $n$. Vậy định lý Chebotarev cho mỗi lớp thặng dư $a$ nguyên tố cùng nhau với $n$ mật độ $1/\varphi(n)$ trong các số nguyên tố. Đây là định lý Dirichlet về số nguyên tố trong cấp số cộng, ở dạng mạnh. @prop:cycl-primes-1-mod-n đã chứng minh trường hợp $a = 1$, không có mật độ.

::: check chk:cgal-chebotarev
1. Mật độ của các số nguyên tố $p$ làm cho $x^4 + 1$ tách thành các nhân tử tuyến tính modulo $p$ là bao nhiêu? Đó là những số nguyên tố nào?
2. Với một đa thức bậc ba bất khả quy có nhóm $A_3$, những mẫu nào xuất hiện, và với mật độ nào?
3. Các mẫu của một đa thức bậc bốn bất khả quy $f$ trên 1000 số nguyên tố có $1\,3$ và $4$. $G$ có thể là nhóm nào?
:::
