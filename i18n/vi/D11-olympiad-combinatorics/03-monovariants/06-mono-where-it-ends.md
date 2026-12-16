---
title: "Nơi quá trình kết thúc"
source: content/D11-olympiad-combinatorics/03-monovariants/06-mono-where-it-ends.md
source_hash: "7ae53e72"
translator: agent
reviewed_by: ""
---

Một đơn biến ngừng giảm cho ta biết điều gì đó về các trạng thái nơi nó dừng lại. Nếu $f$ là một số tự nhiên không bao giờ tăng, thì $f$ không đổi từ một bước nào đó trở đi, và mọi nước đi về sau giữ $f$ cố định. Khi ta biết những nước đi nào giữ $f$ cố định, ta biết nhiều về cách quá trình kết thúc. Bài toán cuối của chương dùng ý tưởng này.

## Ngân hàng Oslo

::: example ex:mono-oslo (IMO 2022, Bài 1)
Ngân hàng Oslo phát hành các đồng xu bằng nhôm, A, và bằng đồng thiếc, B. Marianne có $n$ đồng xu mỗi loại, xếp thành một hàng theo thứ tự bất kỳ. Một chuỗi là một dãy các đồng xu cạnh nhau cùng loại. Cố định $k$ với $1 \le k \le 2n$. Cô lặp lại nước đi sau: cô lấy chuỗi dài nhất chứa đồng xu thứ $k$ tính từ trái, và chuyển nó, giữ nguyên thứ tự, về đầu bên trái của hàng. Tìm mọi cặp $(n, k)$ sao cho, với mọi hàng ban đầu, tại một thời điểm nào đó $n$ đồng xu bên trái nhất đều cùng một loại.
:::

Đây là Bài 1 tại kỳ thi Olympic tổ chức ở Oslo [@imo2022]. Đề bài đưa ra ví dụ $n = 4$, $k = 4$, với các hàng AABBBABA, BBBAAABA, AAABBBBA, BBBBAAAA, sau đó hàng giữ nguyên. @fig:mono-oslo vẽ một lần chạy với $n = 4$ và $k = 5$.

::: figure fig:mono-oslo {fig=d11-mono-oslo}
Nước đi của Ngân hàng Oslo với $n = 4$ và $k = 5$. Hình tam giác đánh dấu vị trí thứ năm. Trong mỗi hàng, chuỗi được viền chứa đồng xu thứ năm, và nó chuyển về đầu bên trái để cho hàng tiếp theo. Số chuỗi giảm từ 6 xuống 5, 4 và 2, và hàng cuối có bốn đồng xu A ở bên trái.
:::

Chia hàng thành các khối của nó, tức các chuỗi dài nhất, sao cho các khối cạnh nhau khác loại. Mỗi nước đi đưa cả một khối lên đầu. $n$ đồng xu bên trái nhất cùng một loại khi và chỉ khi khối đầu tiên chứa cả $n$ đồng xu thuộc loại của nó, tức là khi hàng có 2 khối. Vậy ta theo dõi số khối, $c$.

## Số khối không bao giờ tăng

Các khối luân phiên về loại, nên khối đầu và khối cuối cùng loại khi và chỉ khi $c$ lẻ. Một nước đi đưa khối $X$ chứa đồng xu thứ $k$ lên đầu. Có ba trường hợp.

- $X$ là khối đầu tiên. Không có gì thay đổi, và sẽ không bao giờ có gì thay đổi, vì đồng xu thứ $k$ vẫn nằm trong khối đầu tiên.
- $X$ nằm ngặt giữa khối đầu và khối cuối. Hai khối láng giềng của nó cùng loại, và khi $X$ rời đi chúng nhập lại: $c$ giảm 2. Ở đầu hàng, $X$ nhập vào khối đầu cũ nếu hai khối cùng loại; nếu không, $X$ là một khối mới. Vậy $c$ giảm 1 hoặc 2.
- $X$ là khối cuối, và $c \ge 2$. Việc bỏ nó đi làm $c$ giảm 1, và không có khối nào nhập lại. Ở đầu hàng, $X$ nhập vào khối đầu cũ khi và chỉ khi hai khối cùng loại, tức là khi $c$ lẻ. Vậy $c$ giảm 1 khi $c$ lẻ và giữ nguyên khi $c$ chẵn.

Trong mọi trường hợp $c$ không bao giờ tăng, nên $c$ là một đơn biến. Nó là một số tự nhiên, nên từ một nước đi nào đó trở đi nó không đổi. Khi đó mỗi nước đi về sau hoặc lấy khối đầu tiên, và hàng không bao giờ thay đổi nữa, hoặc lấy khối cuối trong khi $c$ chẵn. Trong trường hợp thứ hai, nước đi đặt khối cuối lên đầu và dời các khối khác sang phải một chỗ, nên nó xoay vòng thứ tự các khối đi một bước.

## Đáp số

::: proposition prop:mono-oslo (Những đồng xu của Ngân hàng Oslo)
Với mọi hàng ban đầu, $n$ đồng xu bên trái nhất tại một thời điểm nào đó cùng một loại khi và chỉ khi $n \le k \le \lceil 3n/2 \rceil$.
:::

::: proof
Trước hết cho $n \le k \le \lceil 3n/2 \rceil$. Từ một nước đi nào đó trở đi, $c$ không đổi. Nếu $c = 2$ thì ta xong, nên giả sử $c \ge 3$ mãi mãi, và xét các nước đi sau khi $c$ đã không đổi.

Giả sử một nước đi lấy khối đầu tiên. Khi đó khối đầu tiên chứa đồng xu thứ $k$, nên nó có ít nhất $k \ge n$ đồng xu. Nó chứa cả $n$ đồng xu thuộc loại của nó, và hàng có 2 khối, trái với $c \ge 3$.

Vậy mọi nước đi đều lấy khối cuối, và $c$ chẵn, nên $c \ge 4$. Nước đi xoay vòng thứ tự các khối đi một bước, nên trong vòng $c$ nước đi mỗi khối đều là khối cuối một lần. Khối cuối luôn chứa đồng xu thứ $k$, nên nó trải từ vị trí $k$ hoặc sớm hơn tới vị trí $2n$, và nó có ít nhất $2n - k + 1$ đồng xu. Vậy mọi khối đều có ít nhất $2n - k + 1$ đồng xu. Ít nhất hai khối gồm các đồng xu A, vì $c \ge 4$, và chỉ có $n$ đồng xu A. Do đó $2(2n - k + 1) \le n$, tức là $k \ge \frac{3n}{2} + 1$. Số này lớn hơn $\lceil 3n/2 \rceil$, trái với cách chọn $k$. Vậy tại một thời điểm nào đó $c = 2$.

Bây giờ cho $k < n$. Bắt đầu với $\mathrm{A}^{n-1}\mathrm{B}^n\mathrm{A}$, tức là $n - 1$ đồng xu A, rồi $n$ đồng xu B, rồi một đồng xu A. Đồng xu thứ $k$ nằm trong khối đầu tiên, nên hàng không bao giờ thay đổi, và $n$ đồng xu bên trái nhất của nó là $n - 1$ đồng xu A và một đồng xu B.

Cuối cùng, cho $k > \lceil 3n/2 \rceil$, sao cho $n \ge 2$. Viết $p = \lceil n/2 \rceil$ và $q = \lfloor n/2 \rfloor$, sao cho $p + q = n$ và $q \ge 1$. Bắt đầu với $\mathrm{A}^p \mathrm{B}^p \mathrm{A}^q \mathrm{B}^q$. Khối cuối có $q$ đồng xu và lấp các vị trí từ $2n - q + 1 = \lceil 3n/2 \rceil + 1$ tới $2n$, nên nó chứa đồng xu thứ $k$. Nước đi cho $\mathrm{B}^q \mathrm{A}^p \mathrm{B}^p \mathrm{A}^q$, lại với một khối cuối gồm $q$ đồng xu. Nước đi tiếp theo cho $\mathrm{A}^q \mathrm{B}^q \mathrm{A}^p \mathrm{B}^p$, có khối cuối gồm $p \ge q$ đồng xu và do đó cũng chứa đồng xu thứ $k$. Các hàng đi vòng quanh một chu trình bốn hàng, hoặc hai hàng khi $p = q$, mỗi hàng có 4 khối, và $n$ đồng xu bên trái nhất không bao giờ cùng một loại.
:::

Với $n = 4$ các giá trị tốt của $k$ là 4, 5 và 6. Với $n = 5$ chúng là từ 5 tới 8. Một phép tìm kiếm bằng máy tính trên mọi hàng ban đầu xác nhận đáp số với mọi $n$ tới 7. Cận trên $\lceil 3n/2 \rceil$ xuất hiện từ chứng minh. Chứng minh không đoán ra nó; trường hợp chu trình các khối buộc phải có nó, và chu trình các hàng ở phần cuối cho thấy nó đúng.

## Đọc phần kết của một quá trình

Chứng minh có một khuôn mẫu dùng được trong nhiều bài toán. Một đơn biến $c$ không đổi từ một bước nào đó trở đi. Khi đó mọi nước đi về sau giữ $c$ cố định, nên nó thuộc một tập nhỏ các nước đi, ở đây là “lấy khối đầu tiên” và “lấy khối cuối khi $c$ chẵn”. Các nước đi này đủ đơn giản để theo dõi mãi mãi, và chúng cho hình dạng của hàng ở phần kết. Sau đó ta so sánh hình dạng đó với các con số của bài toán, và hoặc nó là mục tiêu, hoặc nó phá vỡ một phép đếm.

Đơn biến không cần giảm ở mọi bước cho điều này. Nó chỉ cần ngừng giảm, và nó phải ngừng, vì một số tự nhiên không bao giờ tăng chỉ giảm hữu hạn lần. Đây là một cách dùng yếu hơn của @thm:mono-stops: quá trình có thể tiếp diễn mãi mãi, nhưng đơn biến của nó ổn định.

::: check chk:mono-where-it-ends
1. Chạy quá trình từ ABABBABA với $n = 4$ và $k = 5$, và ghi lại số khối sau mỗi nước đi.
2. Với $n = 4$ và $k = 7$, kiểm tra rằng hàng AABBAABB quay lại sau hai nước đi. Với $n = 5$ và $k = 9$, chạy quá trình từ AAABBBAABB cho tới khi một hàng quay lại.
3. Giải thích vì sao một nước đi thuộc trường hợp ở giữa có thể làm $c$ giảm 2 nhưng không bao giờ giảm 3.
:::
