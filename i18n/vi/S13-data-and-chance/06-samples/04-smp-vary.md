---
title: Các mẫu dao động
source: content/S13-data-and-chance/06-samples/04-smp-vary.md
source_hash: "e85a9ab8"
translator: agent
reviewed_by: ""
---

Mai chọn một mẫu ngẫu nhiên thứ hai gồm 40 học sinh, và thời gian đọc sách trung bình của nó là 66 phút, không phải 72. Bạn ấy có làm sai không? Không. Các mẫu ngẫu nhiên khác nhau gồm những học sinh khác nhau, nên chúng cho những kết quả khác nhau.

## Nhiều mẫu từ một tổng thể

::: definition def:smp-variation (Sự dao động của mẫu) {lean="none: the school name for the differences between the results of different samples from the same population"}
**Sự dao động của mẫu** là sự khác nhau giữa các kết quả, như số trung bình cộng hay số trung vị, của các mẫu khác nhau lấy từ cùng một tổng thể.
:::

Để thấy sự dao động của mẫu, ta có thể lấy nhiều mẫu ngẫu nhiên từ một tổng thể mà ta đã biết. @fig:smp-means dùng 60 học sinh khối 7, có số trung bình cộng là 70 phút. Một máy tính đã lấy 30 mẫu ngẫu nhiên gồm 4 học sinh và 30 mẫu ngẫu nhiên gồm 16 học sinh, và tìm số trung bình cộng của mỗi mẫu.

::: figure fig:smp-means {fig=s13-smp-means width=1}
Số trung bình cộng của 30 mẫu ngẫu nhiên gồm 4 học sinh (bên trên) và của 30 mẫu ngẫu nhiên gồm 16 học sinh (bên dưới) lấy từ 60 học sinh khối 7, mỗi số được làm tròn đến 5 phút gần nhất. Đường nét đứt là số trung bình cộng của cả 60 học sinh, 70 phút.
:::

Hình vẽ cho thấy hai điều. Thứ nhất, số trung bình cộng của các mẫu nằm ở cả hai phía của 70, không nghiêng về phía nào: các mẫu ngẫu nhiên không bị lệch. Thứ hai, số trung bình cộng của các mẫu lớn hơn nằm sát nhau hơn nhiều. Số trung bình cộng của các mẫu gồm 4 học sinh trải từ 30 đến 145 phút, còn số trung bình cộng của các mẫu gồm 16 học sinh chỉ từ 50 đến 85 phút. Một mẫu ngẫu nhiên lớn hơn thường cho một ước lượng gần sự thật hơn.

Điều thứ hai này ở đây là một điều rút ra từ kinh nghiệm. Các tập sau chứng minh nó bằng ngôn ngữ của xác suất. Nhưng một phần của nó có thể chứng minh ngay bây giờ: mọi số trung bình cộng mà các mẫu gồm $n$ phần tử có thể có đều nằm trong một khoảng ngày càng hẹp khi $n$ tăng.

::: proposition prop:smp-narrow (Các số trung bình cộng có thể có của mẫu thu hẹp lại)
Một tổng thể có $N$ giá trị. Với $n$ từ 1 đến $N$, gọi $L_n$ là số trung bình cộng của $n$ giá trị nhỏ nhất và $H_n$ là số trung bình cộng của $n$ giá trị lớn nhất. Khi đó:

1. số trung bình cộng của mọi mẫu gồm $n$ phần tử nằm từ $L_n$ đến $H_n$;
2. $L_n \leq L_{n+1}$ và $H_{n+1} \leq H_n$ với $n$ nhỏ hơn $N$;
3. $L_N$ và $H_N$ đều bằng số trung bình cộng của tổng thể.
:::

::: proof
Sắp xếp các giá trị của tổng thể theo thứ tự: $x_1 \leq x_2 \leq \dots \leq x_N$.

1. Sắp xếp các giá trị của một mẫu gồm $n$ phần tử theo thứ tự: $y_1 \leq y_2 \leq \dots \leq y_n$. Với mỗi $i$, các giá trị $y_1, \dots, y_i$ là $i$ giá trị của tổng thể không lớn hơn $y_i$. Vậy giá trị nhỏ thứ $i$ của tổng thể không lớn hơn $y_i$, tức là $x_i \leq y_i$. Cộng lại, $y_1 + \dots + y_n \geq x_1 + \dots + x_n$, và chia cho $n$ ta được số trung bình cộng của mẫu không nhỏ hơn $L_n$. Tương tự, nó không lớn hơn $H_n$.
2. Giá trị $x_{n+1}$ không nhỏ hơn mỗi giá trị $x_1, \dots, x_n$, nên nó không nhỏ hơn số trung bình cộng $L_n$ của chúng. Khi đó $L_{n+1} = \dfrac{n \times L_n + x_{n+1}}{n + 1} \geq \dfrac{n \times L_n + L_n}{n + 1} = L_n$. Tương tự, $H_{n+1} \leq H_n$.
3. $N$ giá trị nhỏ nhất và $N$ giá trị lớn nhất đều là tất cả các giá trị của tổng thể.
:::

@fig:smp-funnel cho thấy các khoảng từ $L_n$ đến $H_n$ với một tổng thể gồm 10 giá trị có số trung bình cộng 9.

::: figure fig:smp-funnel {fig=s13-smp-funnel width=1}
Tổng thể 2, 3, 5, 6, 8, 9, 11, 12, 15, 19 có số trung bình cộng 9. Với mỗi $n$, thanh chạy từ $L_n$ đến $H_n$: mọi mẫu gồm $n$ phần tử có số trung bình cộng nằm trên thanh này. Các thanh ngắn dần khi $n$ tăng, cho đến khi chỉ còn điểm 9 với $n = 10$.
:::

::: example ex:smp-narrow (Khoảng cho các mẫu gồm 5 phần tử)
Với tổng thể của @fig:smp-funnel, hãy tìm khoảng chứa số trung bình cộng của các mẫu gồm 5 phần tử.

Bước 1. 5 giá trị nhỏ nhất là 2, 3, 5, 6, 8, có tổng là 24. Vậy $L_5 = 24 \div 5 = 4.8$.

Bước 2. 5 giá trị lớn nhất là 9, 11, 12, 15, 19, có tổng là 66. Vậy $H_5 = 66 \div 5 = 13.2$.

Bước 3. Theo @prop:smp-narrow, mọi mẫu gồm 5 phần tử có số trung bình cộng nằm từ 4.8 đến 13.2. Với các mẫu gồm 1 phần tử, khoảng này là từ 2 đến 19.
:::

::: example ex:smp-not-variation (Một phản ví dụ: một lỗi không phải là sự dao động của mẫu)
Hai mẫu ngẫu nhiên gồm 10 học sinh cho thời gian đọc sách trung bình là 68 và 95 phút. Mai kiểm tra mẫu thứ hai và thấy rằng một học sinh nói 30 phút, nhưng bạn ấy đã ghi 300. Với giá trị đúng, số trung bình cộng là 68 phút. Chênh lệch 27 phút là một lỗi trong dữ liệu, không phải sự dao động của mẫu. Sự dao động của mẫu chỉ đến từ việc chọn những phần tử khác nhau.
:::

::: pitfall pit:smp-one-small (Tin vào một mẫu nhỏ)
Sam lấy một mẫu ngẫu nhiên gồm 4 học sinh và được số trung bình cộng 135 phút. Bạn ấy nói với cả lớp rằng học sinh khối 7 đọc sách khoảng 135 phút mỗi tuần. Trong @fig:smp-means, một số mẫu gồm 4 học sinh có số trung bình cộng cách xa 70. Một mẫu nhỏ có thể sai lệch nhiều, ngay cả khi nó ngẫu nhiên. Hãy dùng một mẫu lớn hơn, hoặc cho người đọc biết mẫu nhỏ đến mức nào.
:::

::: check chk:smp-vary
1. Hai mẫu ngẫu nhiên gồm 10 học sinh có chiều cao trung bình là 151 cm và 155 cm. Điều này có cho thấy ai đó đã làm sai không?
2. Trong @fig:smp-means, khoảng biến thiên của số trung bình cộng của các mẫu gồm 4 học sinh là bao nhiêu, và của các mẫu gồm 16 học sinh là bao nhiêu?
3. Tổng thể là 1, 2, 3, 4, 5. Số trung bình cộng nhỏ nhất và lớn nhất có thể có của một mẫu gồm 2 phần tử là bao nhiêu?
4. Mai lấy một mẫu gồm cả 600 học sinh. Số trung bình cộng của nó có thể khác số trung bình cộng của tổng thể không?
:::
