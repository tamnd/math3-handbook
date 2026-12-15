---
title: Trên và dưới số trung bình cộng
source: content/S8-patterns-rules-and-data/08-the-mean/03-fsh-balance.md
source_hash: "c0a16851"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại các tháp 7, 3, 6 và 4, với số trung bình cộng 5, ở @fig:fsh-gaps. Tháp của Kim vượt số trung bình cộng 2 khối, và tháp của Mai vượt 1 khối. Gộp lại là 3 khối vượt trên số trung bình cộng. Tháp của Ben thiếu 2 khối so với số trung bình cộng, và tháp của Sam thiếu 1 khối. Gộp lại là 3 khối thiếu. Phần vượt trên số trung bình cộng bằng phần thiếu dưới nó.

::: figure fig:fsh-gaps {fig=s8-fsh-gaps width=0.66}
Các tháp 7, 3, 6 và 4 và số trung bình cộng 5 của chúng. Trên đường kẻ: $2 + 1 = 3$ khối. Dưới đường kẻ, nét đứt: $2 + 1 = 3$ chỗ trống.
:::

::: proposition prop:fsh-balance (Phần vượt bằng phần thiếu)
Với mọi dãy số, tổng các phần mà các số vượt trên số trung bình cộng bằng tổng các phần mà các số thiếu dưới số trung bình cộng.
:::

::: proof (Vì sao lại như vậy)
Khi bạn san bằng các tháp, các khối ở trên đường kẻ là các khối được chuyển đi, và các chỗ trống ở dưới đường kẻ là nơi chúng được chuyển tới. Mỗi khối được chuyển lấp đúng một chỗ trống, và cuối cùng không còn khối nào ở trên đường kẻ và không còn chỗ trống nào ở dưới nó. Vậy số khối ở trên đường kẻ bằng số chỗ trống ở dưới nó.
:::

Đây là lý do số trung bình cộng là một điểm cân bằng. Hãy đặt một quả cân ở mỗi vạch 3, 4, 6 và 7 trên một cái thước, như ở @fig:fsh-seesaw. Cái thước thăng bằng trên một cái nêm đặt ở 5, số trung bình cộng. Các quả cân ở 6 và 7 nằm bên phải 5 một khoảng là 1 và 2, và các quả cân ở 4 và 3 nằm bên trái một khoảng là 1 và 2.

::: figure fig:fsh-seesaw {fig=s8-fsh-seesaw width=1}
Các quả cân đặt ở 3, 4, 6 và 7 trên một cái thước. Cái thước thăng bằng trên một cái nêm đặt ở số trung bình cộng của chúng, 5.
:::

Quy tắc này cũng cho bạn biết rằng số trung bình cộng không bao giờ lớn hơn số lớn nhất, và không bao giờ nhỏ hơn số nhỏ nhất. Nếu mọi số đều ở dưới số trung bình cộng, thì sẽ không có gì ở trên để cân bằng với chúng.

::: example ex:fsh-estimate (Hãy đoán số trung bình cộng trước)
Các số 48, 52, 47 và 53 đều gần 50. Hãy kiểm tra 50 bằng quy tắc: 48 thiếu 2, 52 vượt 2, 47 thiếu 3 và 53 vượt 3. Phần vượt và phần thiếu đều là 5, nên số trung bình cộng là 50. Kiểm tra: $48 + 52 + 47 + 53 = 200$ và $200 \div 4 = 50$.
:::

::: pitfall pit:fsh-middle (Số trung bình cộng không phải là điểm chính giữa số nhỏ nhất và số lớn nhất)
Với 1, 2, 3 và 10, Ben nói rằng số trung bình cộng nằm chính giữa 1 và 10, nên nó là 5.5. Nhưng tổng là 16, và $16 \div 4 = 4$. Mọi số đều được tính, chứ không chỉ số nhỏ nhất và số lớn nhất.
:::

::: check chk:fsh-balance
1. Số trung bình cộng của 4, 9, 5 và 6 là 6. Hãy kiểm tra quy tắc “phần vượt bằng phần thiếu”.
2. Các quả cân đặt ở 2, 5 và 8 trên một cái thước. Cái thước thăng bằng ở đâu?
3. Số trung bình cộng của 3, 5 và 6 có thể là 7 không? Hãy giải thích mà không cộng.
:::
