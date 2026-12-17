---
title: "Vượt ra ngoài mặt phẳng"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/07-pbt-next.md
source_hash: "162ad2e6"
translator: agent
reviewed_by: ""
---

Định lý Poincaré-Bendixson nói rằng các nghiệm bị chặn của một hệ phẳng có tương lai đơn giản: chúng dừng lại ở các điểm cân bằng, trên các quỹ đạo tuần hoàn, hoặc trên các chuỗi điểm cân bằng và quỹ đạo. Chứng minh của nó dựa trên định lý đường cong Jordan, và mục này cho thấy hai hệ mà ở đó định lý đó không còn đúng và kết luận cũng không còn đúng theo.

## Một dòng trên mặt xuyến

Mặt xuyến $\mathbb{T}^2 = \mathbb{R}^2 / \mathbb{Z}^2$ là hình vuông $[0, 1]^2$ với các cạnh đối diện được dán lại. Một trường trên $\mathbb{R}^2$ tuần hoàn chu kỳ $1$ theo cả hai biến xác định một dòng trên đó. Lấy trường hằng
$$ \theta_1' = 1 , \qquad \theta_2' = a , $$
với các nghiệm $(\theta_1 + t, \theta_2 + a t)$ lấy theo modulo $1$. Nó không có điểm cân bằng. Nếu $a = p/q$ hữu tỉ thì mọi quỹ đạo đều tuần hoàn với chu kỳ $q$. Nếu $a$ vô tỉ thì không quỹ đạo nào tuần hoàn, và mỗi quỹ đạo trù mật trong mặt xuyến. Các điểm của nó tại các thời điểm $t = 0, 1, 2, \dots$ nằm trên đường tròn $\theta_1 = \theta_1(0)$ tại các độ cao $\theta_2(0) + k a$ theo modulo $1$. Theo @exr:pbt-torus các độ cao này trù mật trong $[0, 1]$. Vậy $\omega(\boldsymbol{\xi})$ là toàn bộ mặt xuyến với mọi $\boldsymbol{\xi}$. Nó là một tập compact bất biến không có điểm cân bằng nhưng không phải là một quỹ đạo tuần hoàn.

Chứng minh của @thm:pbt-monotone đổ vỡ ở đây. Đường tròn $\theta_1 = 0$ là một đoạn cắt ngang mà mọi quỹ đạo cắt một lần sau mỗi đơn vị thời gian. Nhưng một đường cong đóng tạo bởi một cung quỹ đạo và một mảnh của đường tròn này không chia cắt mặt xuyến. Vậy quỹ đạo có thể quay lại đường tròn ở bất kỳ phía nào của các điểm cắt trước đó, và các điểm cắt không nhất thiết đơn điệu.

## Ba chiều

Trong $\mathbb{R}^3$ một đường cong đóng hoàn toàn không chia cắt không gian, và các nghiệm bị chặn có thể phức tạp hơn nhiều. Hệ Lorenz @eq:dep-lorenz với $\sigma = 10$, $\beta = 8/3$ và $\rho = 28$ có các nghiệm bị chặn theo @prop:dep-lorenz-bounded. Cả ba điểm cân bằng đều không ổn định, và các nghiệm tính được không dừng lại ở một điểm cân bằng cũng không tiến tới một quỹ đạo tuần hoàn. Chúng cuộn quanh một trong hai điểm cân bằng không tầm thường vài vòng, chuyển sang điểm kia theo một thứ tự trông như ngẫu nhiên, và ở gần một tập có thể tích bằng không, là tập hút Lorenz. Các nghiệm ở gần nhau tách xa nhau với tốc độ mũ, như Chương 4 đã cho thấy. Năm 2002 Tucker đã chứng minh, bằng một chứng minh có máy tính hỗ trợ, rằng tập hút tồn tại và có sự phụ thuộc nhạy cảm này.

Như vậy định lý đánh dấu ranh giới giữa mặt phẳng, nơi các nghiệm bị chặn của hệ ôtônôm có hành vi đơn giản, và các chiều cao hơn, nơi hỗn loạn có thể xảy ra. Một bộ dao động có ngoại lực như $x'' + b x' + \sin x = A \cos \omega t$ là một hệ trong mặt phẳng, nhưng nó không ôtônôm. Thêm thời gian làm biến thứ ba biến nó thành một hệ ôtônôm trong ba chiều, và các nghiệm của nó có thể hỗn loạn.

## Đi tiếp đến đâu

Đây là chương cuối của N4. Các tập tiếp nối các chủ đề của nó là những tập sau.

- N10 Hệ động lực (sau N4 và G1) nghiên cứu dòng và ánh xạ như những đối tượng. Các chủ đề của nó gồm ổn định cấu trúc, rẽ nhánh, ánh xạ Poincaré trong số chiều cao hơn, móng ngựa, tập hút Lorenz và các dòng trên mặt xuyến.
- N9 Phương trình đạo hàm riêng (sau N4 và N8) tách các phương trình cổ điển thành các bài toán Sturm-Liouville của Chương 8, và dùng lý thuyết tồn tại của Chương 3 cho các đặc trưng của phương trình cấp một.
- N23 Hàm đặc biệt (sau N4 và N8) xây dựng các hàm Bessel, Legendre, Hermite và Airy từ các nghiệm dạng chuỗi của Chương 6, cùng với các dạng tiệm cận của chúng.
- C8 Cơ học cổ điển (sau N4 và G4) viết các phương trình chuyển động dưới dạng hệ Hamilton, với các định luật bảo toàn của Chương 11 và lý thuyết ổn định của Chương 10.
- C1 Giải tích số trình bày sâu các phương pháp của @sec:foe-numerics, với việc điều khiển độ dài bước, các phương trình cứng và việc tính các quỹ đạo tuần hoàn.
- N5 tiếp tục phương pháp chuỗi của Chương 6 trong miền phức.

::: check chk:pbt-next
1. Với dòng trên mặt xuyến có $a = 2/3$, chu kỳ của mỗi quỹ đạo là bao nhiêu, và $\omega(\boldsymbol{\xi})$ là gì?
2. Bước nào trong chứng minh của @thm:pbt-poincare-bendixson đổ vỡ trên mặt xuyến?
3. Vì sao định lý Poincaré-Bendixson không loại trừ hỗn loạn cho con lắc có ngoại lực?
:::
