---
title: Một kế hoạch cho mọi phương trình
source: content/S11-expressions-and-equations/08-fractions-brackets/05-a-plan-for-any-equation.md
source_hash: "869e9516"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có một công cụ cho mỗi thứ có thể làm một phương trình trở nên khó: phân số, số thập phân, dấu ngoặc, và chữ ở cả hai vế. Xếp các công cụ theo một thứ tự cố định, bạn được một kế hoạch. @fig:fra-plan vẽ kế hoạch thành một chuỗi các bước, bên cạnh là một ví dụ dài.

::: figure fig:fra-plan {fig=s11-fra-plan width=0.8}
Kế hoạch là một chuỗi năm bước và một bước thử lại. Bên cạnh mỗi bước là phương trình sau bước đó, cho ví dụ $\frac{x - 1}{2} - \frac{x - 3}{3} = 2 - \frac{x}{6}$. Bước thử lại thay $x = \frac{9}{2}$ vào phương trình ban đầu, và hai vế đều bằng $\frac{5}{4}$.
:::

::: algorithm alg:fra-plan (Kế hoạch giải một phương trình bậc nhất)
Để giải một phương trình bậc nhất có phân số, số thập phân hoặc dấu ngoặc:

1. Khử mẫu và bỏ các số thập phân: nhân mọi hạng tử với một bội chung của các mẫu số.
2. Khai triển các dấu ngoặc. Chú ý dấu đứng trước mỗi dấu ngoặc.
3. Thu gọn các hạng tử đồng dạng ở mỗi vế.
4. Chuyển các hạng tử chứa $x$ sang một vế và các số sang vế kia.
5. Chia hai vế cho hệ số của $x$.
6. Thử lại đáp số trong phương trình ban đầu, không phải trong một phương trình sau đó.
:::

Mỗi bước trong năm bước đầu cho một phương trình tương đương, nên phương trình cuối cùng có cùng các nghiệm với phương trình đầu tiên. Bước thử lại tìm ra một lỗi tính nhầm. Hãy thử lại trong phương trình ban đầu, vì một lỗi ở bước 2 cũng nằm ẩn trong mọi phương trình sau đó.

::: example ex:fra-plan-long (Mọi bước của kế hoạch)
Giải $\frac{x - 1}{2} - \frac{x - 3}{3} = 2 - \frac{x}{6}$.

Các mẫu số là 2, 3 và 6. Bội chung nhỏ nhất của chúng là 6.

$$
\begin{aligned} \frac{x - 1}{2} - \frac{x - 3}{3} &= 2 - \frac{x}{6} && \text{phương trình} \\ 3(x - 1) - 2(x - 3) &= 12 - x && \text{bước 1: nhân mọi hạng tử với } 6 \\ 3x - 3 - 2x + 6 &= 12 - x && \text{bước 2: khai triển, } -2 \cdot (-3) = 6 \\ x + 3 &= 12 - x && \text{bước 3: thu gọn các hạng tử đồng dạng} \\ 2x &= 9 && \text{bước 4: cộng } x \text{, trừ } 3 \\ x &= \tfrac{9}{2} && \text{bước 5: chia cho } 2 \end{aligned}
$$

Bước 6, thử lại. Với $x = \frac{9}{2}$, vế trái là $\frac{7/2}{2} - \frac{3/2}{3} = \frac{7}{4} - \frac{1}{2} = \frac{5}{4}$. Vế phải là $2 - \frac{9}{12} = 2 - \frac{3}{4} = \frac{5}{4}$. Hai vế bằng nhau, nên $x = \frac{9}{2}$.

Hãy che vế phải của mỗi dòng và làm lại các bước trên giấy. Ở bước 1, hãy để ý rằng số 2 ở vế phải cũng được nhân, và các tử số vẫn giữ dấu ngoặc của chúng.
:::

Kế hoạch này cũng dùng được khi phương trình có cả số thập phân lẫn phân số. Hãy bỏ cả hai trong một bước với một bội chung.

::: example ex:fra-plan-mixed (Số thập phân và phân số cùng lúc)
Giải $0.5(x + 4) = \frac{x + 14}{4}$. Số $0.5$ là $\frac{1}{2}$, nên các mẫu số là 2 và 4, và bạn nhân với 4.

$$
\begin{aligned} 0.5(x + 4) &= \frac{x + 14}{4} && \text{phương trình} \\ 2(x + 4) &= x + 14 && \text{bước 1: nhân với } 4 \\ 2x + 8 &= x + 14 && \text{bước 2: khai triển} \\ x &= 6 && \text{bước 4: trừ } x \text{ và } 8 \end{aligned}
$$

Thử lại: $0.5 \cdot 10 = 5$ và $\frac{20}{4} = 5$.
:::

::: remark rem:fra-skip (Bỏ qua bước bạn không cần)
Kế hoạch là một danh sách công cụ, không phải quy tắc bắt dùng từng cái. Trong $3x + 4 = 19$ không có gì để khử mẫu, khai triển hay thu gọn, nên bạn bắt đầu từ bước 4. Trong $4(x + 1) = 20$, chia trước thì nhanh hơn. Đôi khi mọi chữ đều mất đi ở bước 4. Khi đó phương trình đúng với mọi số hoặc không đúng với số nào. Chương 12 nghiên cứu các phương trình này, trong đó có các [[identity>|hằng đẳng thức]].
:::

::: check chk:fra-plan
1. Giải $\frac{2(x - 1)}{3} = \frac{x + 4}{2}$ theo kế hoạch. Gọi tên từng bước.
2. Bạn cần những bước nào của kế hoạch cho $3x + 4 = 19$?
3. Giải $0.2(x - 5) = \frac{x}{10}$.
:::
