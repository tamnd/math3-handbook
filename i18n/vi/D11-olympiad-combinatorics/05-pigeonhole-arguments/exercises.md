---
title: Bài tập
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/exercises.md
source_hash: "07043f31"
translator: agent
reviewed_by: ""
---

::: exercise exr:php-name-boxes {level=1}
Với mỗi mệnh đề, hãy chỉ ra các đối tượng và các hộp, và đưa ra chứng minh. (a) Trong $n + 1$ số nguyên bất kỳ, có hai số khác nhau một bội của $n$. (b) Trong năm điểm lưới bất kỳ, có hai điểm có trung điểm là một điểm lưới. (c) Trong 51 số bất kỳ lấy từ $1, 2, \dots, 100$, có hai số không có ước chung nào lớn hơn 1.
:::

::: exercise exr:php-egz-sharp {level=1}
(a) Kiểm tra rằng không có ba số nào trong các số $0, 0, 1, 1$ có tổng chia hết cho 3. (b) Thêm một số nguyên thứ năm $x$ vào. Với mỗi số dư của $x$ theo môđun 3, tìm ba số trong năm số có tổng chia hết cho 3.
:::

::: exercise exr:php-triangle-area {level=1}
Năm mươi mốt điểm nằm trong một hình vuông cạnh 1, và không có ba điểm nào trong số đó nằm trên một đường thẳng. Chứng tỏ rằng có ba điểm trong số đó là các đỉnh của một tam giác có diện tích nhiều nhất $\frac{1}{50}$. (Một tam giác nằm trong một hình vuông có diện tích nhiều nhất bằng một nửa diện tích hình vuông. Hãy chứng minh cả điều này, với một đường thẳng nằm ngang qua đỉnh ở giữa của tam giác.)
:::

::: exercise exr:php-nine-numbers {level=1}
(a) Đếm các đối tượng và các hộp trong chứng minh của @prop:php-equal-sums với chín số có hai chữ số, và giải thích vì sao chứng minh thất bại. (b) Với $k$ số chọn từ $1, 2, \dots, 100$, như trong @ex:pig-equal-sums, tìm $k$ nhỏ nhất mà cùng phép đếm đó hoạt động.
:::

::: exercise exr:php-schur-three {level=1}
Một hội có các hội viên đến từ ba nước, đánh số $1, 2, \dots, 16$. (a) Chạy chứng minh của @prop:php-society để chỉ ra rằng có một hội viên mà số của người đó bằng tổng các số của hai hội viên cùng nước với mình, hoặc bằng hai lần số của một hội viên như vậy. (b) Dùng cách tô màu của D1 Chương 14, với các lớp $\{1, 4, 10, 13\}$, $\{2, 3, 11, 12\}$ và $\{5, 6, 7, 8, 9\}$, để chỉ ra rằng 13 hội viên là không đủ.
:::

::: exercise exr:php-cycle-small {level=1}
(a) Với các số nguyên $1, 1, -1, 1, -1$ quanh một vòng tròn, tính các tổng riêng từ mỗi điểm xuất phát trong năm điểm, và tìm điểm xuất phát của @lem:php-cycle. (b) Với các số nguyên có tổng bằng 0 quanh một vòng tròn, chứng tỏ rằng có một điểm xuất phát mà mọi tổng riêng đều ít nhất bằng 0, và rằng $1, -1, 1, -1$ có hai điểm xuất phát như vậy.
:::

::: exercise exr:php-cycle-count {level=2}
Dùng @lem:php-cycle để đếm các dãy gồm $n + 1$ số hạng $+1$ và $n$ số hạng $-1$ có mọi tổng riêng đều dương. Chứng tỏ rằng có $\frac{1}{2n+1} \binom{2n+1}{n}$ dãy như vậy, và liệt kê chúng với $n = 2$. (Trước hết hãy chứng tỏ rằng $2n + 1$ phép xoay vòng của một dãy như vậy đều khác nhau.)
:::

::: exercise exr:php-distinct-sums {level=2}
Cho $n$ số nguyên dương có $2^n$ tập con với $2^n$ tổng khác nhau, tính cả tập rỗng với tổng 0. Chứng tỏ rằng số lớn nhất trong các số đó ít nhất là $(2^n - 1)/n$. Suy ra lại @prop:php-equal-sums, và kiểm tra cận này với tám số của Mục 1.
:::

::: exercise exr:php-egz-six {level=2}
Chứng minh trường hợp $n = 6$ của @thm:php-egz từ các trường hợp $n = 2$ và $n = 3$: trong 11 số nguyên bất kỳ, có sáu số có tổng chia hết cho 6.
:::

::: exercise exr:php-chess {level=2}
Một kỳ thủ chuẩn bị cho một giải đấu trong 11 tuần. Cô chơi ít nhất một ván mỗi ngày, và nhiều nhất 12 ván mỗi tuần. Chứng tỏ rằng trong một chuỗi ngày liên tiếp nào đó cô chơi đúng 21 ván. (Gọi $a_i$ là số ván trong $i$ ngày đầu, và xét các số $a_i$ và $a_i + 21$.)
:::

::: exercise exr:php-chain-space {level=2}
Các điểm trong không gian có các tọa độ $x$ khác nhau, các tọa độ $y$ khác nhau và các tọa độ $z$ khác nhau. Chứng tỏ rằng trong $n^4 + 1$ điểm bất kỳ như vậy có $n + 1$ điểm mà, khi sắp theo $x$, có các tọa độ $y$ tăng hoặc giảm và các tọa độ $z$ tăng hoặc giảm.
:::

::: exercise exr:php-subsetsum-run {level=2 compute=true}
Sửa phép thử của examples/D11/subsetsum để nó lấy mười số khác nhau từ $1, 2, \dots, 100$, như trong @ex:pig-equal-sums. Chứng minh cho cận nào đối với số tập con mà chương trình xem xét? Chạy 5000 tập ngẫu nhiên, và so sánh số lớn nhất mà bạn thấy với cận đó.
:::

::: exercise exr:php-ellipse {level=2}
Với những $c > 0$ nào thì @thm:php-minkowski chỉ ra rằng elip $x^2 + 5y^2 < c$ chứa một điểm lưới khác gốc tọa độ? Với những $c$ nào thì điều này đúng? So sánh hai câu trả lời.
:::

::: exercise exr:php-imo2001-p4 {level=3}
Cho $n$ là một số nguyên lẻ lớn hơn 1, và cho $k_1, k_2, \dots, k_n$ là các số nguyên cho trước. Với mỗi hoán vị trong $n!$ hoán vị $a = (a_1, a_2, \dots, a_n)$ của $1, 2, \dots, n$, đặt $S(a) = k_1 a_1 + k_2 a_2 + \dots + k_n a_n$. Chứng minh rằng có hai hoán vị $b \ne c$ sao cho $n!$ chia hết $S(b) - S(c)$. Đây là Bài 4 của IMO 2001 [@imo2001].
:::

::: exercise exr:php-egz-product {level=3}
Chứng tỏ rằng nếu @thm:php-egz đúng với $m$ và với $n$, thì nó đúng với $mn$.
:::

::: exercise exr:php-blichfeldt-k {level=3}
Cho $k \ge 1$ là một số nguyên, và cho $R$ là một miền bị chặn có diện tích lớn hơn $k$. Chứng tỏ rằng $R$ chứa $k + 1$ điểm khác nhau sao cho hiệu của hai điểm bất kỳ trong số đó là một điểm lưới.
:::

::: exercise exr:php-tangent {level=3}
Chứng tỏ rằng trong bảy số thực bất kỳ có hai số $x$ và $y$ với
$$ 0 \le \frac{x - y}{1 + xy} \le \frac{1}{\sqrt3} . $$
(Viết mỗi số dưới dạng $\tan t$ với $-\frac\pi2 < t < \frac\pi2$.)
:::

::: exercise exr:php-board-n {level=3}
Các số $1, 2, \dots, n^2$ được viết trên một bảng $n \times n$, với $n \ge 2$. Chứng tỏ rằng có hai ô chung một cạnh chứa hai số khác nhau ít nhất $n$, và rằng không thể thay $n$ bằng $n + 1$. (Viết các số lên bảng từng số một, theo thứ tự tăng dần, và dừng ở thời điểm đầu tiên khi một hàng hoặc một cột đầy.)
:::

::: exercise exr:php-dirichlet-minkowski {level=3}
Cho $\alpha$ là một số thực và $N \ge 1$ là một số nguyên. Áp dụng @thm:php-minkowski cho miền gồm mọi $(x, y)$ với $\lvert x \rvert < N + \frac12$ và $\lvert \alpha x - y \rvert < \frac1N$, và tìm các số nguyên $p$ và $q$ với $1 \le q \le N$ và $\lvert q\alpha - p \rvert < \frac1N$.
:::

::: exercise exr:php-schur-factorial {level=3}
Cho $m_1 = 3$ và $m_r = r(m_{r-1} - 1) + 2$ với $r \ge 2$, cận cho $R_r(3)$ của Mục 5. Chứng tỏ rằng $m_r = \lfloor e \cdot r! \rfloor + 1$. (Đặt $u_r = m_r - 1$, và chứng tỏ rằng $u_r = r! \sum_{k=0}^{r} \frac{1}{k!}$.)
:::

::: exercise exr:php-egz-prime {level=4 source=egz1961}
Chứng minh @thm:php-egz với một số nguyên tố $n = p$. Cùng với @exr:php-egz-product, điều này chứng minh định lý với mọi $n$.
:::

## Cùng trao đổi

- Bước khó nhất của một chứng minh chuồng bồ câu là việc chọn hộp. Lấy ba chứng minh của chương này, và trao đổi với một người bạn về cách bạn có thể đã tìm ra các hộp từ đề bài. Trong những chứng minh nào các hộp bị giấu đi?
- @prop:php-equal-sums và @exr:php-distinct-sums chứng minh cùng một sự kiện theo hai chiều. Hãy bàn xem chứng minh nào cho bạn biết nhiều hơn, và chứng minh nào cho ra một chương trình.
- Giảng chứng minh của @prop:php-society cho một người bạn. Vẽ các giai đoạn đầu trên một trường hợp nhỏ, ba màu và 17 đỉnh, và để bạn của bạn tìm tập $S_i$ tiếp theo ở mỗi giai đoạn.
- Một dự án nhỏ: viết một chương trình tô $1, \dots, N$ bằng ba màu bằng cách tìm kiếm, không có $x$, $y$, $x + y$ nào cùng một màu, và tìm $N$ lớn nhất mà nó thành công. So sánh với $S(3) = 13$ và với cận 16 của chứng minh.
