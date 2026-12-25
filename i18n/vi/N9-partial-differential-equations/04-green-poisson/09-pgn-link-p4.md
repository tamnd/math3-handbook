---
title: "Liên kết: chuyển động Brown"
source: content/N9-partial-differential-equations/04-green-poisson/09-pgn-link-p4.md
source_hash: "451c04b3"
translator: agent
reviewed_by: ""
---

Mục này đọc nghiệm của bài toán Dirichlet như một trung bình theo các đường đi ngẫu nhiên.

## Điểm thoát {#sec:pgn-p4-link link=P4}

P3 xây dựng chuyển động Brown trên đường thẳng, và P4 nghiên cứu nó trong $\mathbb{R}^n$. Một hạt xuất phát tại một điểm $x$ của một tập mở bị chặn $U$ và chuyển động ngẫu nhiên, không có hướng ưu tiên. Đường đi của nó liên tục, và với xác suất $1$ nó rời khỏi $U$ vào một thời điểm nào đó. Gọi $X$ là điểm của $\partial U$ nơi hạt rời khỏi $U$ lần đầu tiên. Với một hàm liên tục $g$ trên $\partial U$, đặt
$$ u(x) = \mathbb{E}\big[ g(X) \big] \qquad \text{với điểm xuất phát } x . $$ {#eq:pgn-exit}

Hàm này điều hòa. Cho $\bar B(x, r) \subset U$. Trên đường đi ra, hạt trước hết cắt mặt cầu $\partial B(x, r)$. Theo tính đối xứng, điểm cắt được phân bố đều trên mặt cầu. Từ đó chuyển động bắt đầu lại từ đầu. Vậy $u(x)$ là trung bình của các giá trị $u(y)$ trên mặt cầu, và đó chính là tính chất giá trị trung bình. Chứng minh cần đến tính Markov mạnh, và [@morters2010, Chapter 3] trình bày tính chất này. Kakutani đã tìm ra mối liên hệ này vào năm 1944 [@kakutani1944].

Tại một điểm biên chính quy $x_0$, hàm này nhận giá trị $g(x_0)$: một hạt xuất phát gần $x_0$ sẽ rời khỏi $U$ ở gần $x_0$ với xác suất gần bằng $1$. Tại tâm của hình cầu thủng thì điều này không đúng, vì trong $\mathbb{R}^n$ với $n \ge 2$, đường đi gặp một điểm cho trước khác điểm xuất phát với xác suất $0$. Vậy giá trị $g(0)$ không có ảnh hưởng gì. Đầu mút của gai Lebesgue cũng tương tự: đường đi gần đầu mút tránh được cái gai mảnh với một xác suất không nhỏ.

Với một hình cầu, @thm:pgn-dirichlet-ball giờ đây nói rằng nhân Poisson $K(x, y)$ là mật độ của điểm thoát $X$ đối với $dS$. Với ví dụ mở đầu, điều này có nghĩa như sau. Một hạt xuất phát trên trục ở độ cao $\frac12$ rời khỏi hình cầu đơn vị qua nửa trên của mặt cầu với xác suất $0.8292$. Hàm Green cũng có một ý nghĩa. Với chuyển động có toán tử sinh $\Delta$, số $\int_A G(x, y) \, dy$ là thời gian trung bình mà hạt ở trong $A \subset U$ trước khi nó rời khỏi $U$.

::: check chk:pgn-p4-link
1. Một hạt xuất phát tại $x$ trong vỏ cầu $1 < |x| < 2$ của $\mathbb{R}^3$. Với xác suất nào nó tới mặt cầu bên trong trước?
2. Gọi $u(x)$ là thời gian trung bình cho tới khi một hạt có toán tử sinh $\Delta$ rời khỏi hình cầu đơn vị của $\mathbb{R}^3$. Hàm $u$ giải phương trình nào, và $u(0)$ bằng bao nhiêu?
:::
