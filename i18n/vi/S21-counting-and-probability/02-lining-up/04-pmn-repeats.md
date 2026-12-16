---
title: "Các chữ cái lặp lại"
source: content/S21-counting-and-probability/02-lining-up/04-pmn-repeats.md
source_hash: "f8569f5a"
translator: agent
reviewed_by: ""
---

Bạn có thể tạo được bao nhiêu từ khác nhau từ cả sáu chữ cái của BANANA? Ở đây một “từ” là một thứ tự bất kỳ của các chữ cái, có nghĩa hoặc không có nghĩa, chẳng hạn NABANA hay AAABNN.

Nếu sáu chữ cái đều khác nhau, sẽ có $6! = 720$ từ. Nhưng ba chữ cái A bằng nhau, và hai chữ cái N cũng vậy. Nếu ta đổi chỗ hai chữ cái A, từ không thay đổi. Vậy 720 đếm mỗi từ nhiều lần.

## Gắn nhãn cho các chữ cái bằng nhau

Gắn nhãn cho các chữ cái bằng nhau, để cả sáu chữ cái đều khác nhau:
$$ B, \ A_1, \ A_2, \ A_3, \ N_1, \ N_2. $$
Sáu chữ cái có nhãn này có $6! = 720$ hoán vị. Bây giờ bỏ các nhãn khỏi một hoán vị, chẳng hạn khỏi $A_2 N_1 A_3 B A_1 N_2$. Kết quả là từ ANABAN.

Có bao nhiêu hoán vị có nhãn cho cùng một từ? Lấy từ BANANA. Các nhãn $1, 2, 3$ có thể gắn vào ba chữ cái A của từ này theo $3! = 6$ thứ tự. Với mỗi thứ tự đó, các nhãn $1, 2$ có thể gắn vào hai chữ cái N theo $2! = 2$ thứ tự. Vậy $6 \cdot 2 = 12$ hoán vị có nhãn cho từ BANANA, như @fig:pmn-banana cho thấy. Lập luận tương tự đúng với mỗi từ.

::: figure fig:pmn-banana {fig=s21-pmn-banana width=0.7}
12 hoán vị có nhãn cho từ BANANA khi bỏ các nhãn. Các nhãn trên các chữ cái A có $3! = 6$ thứ tự, và các nhãn trên các chữ cái N có $2! = 2$ thứ tự.
:::

Vậy 720 hoán vị có nhãn chia thành các nhóm 12, mỗi từ một nhóm. Số các từ là $\frac{720}{12} = 60$.

::: theorem thm:pmn-repeats (Hoán vị của các đồ vật lặp lại)
Có $n$ đồ vật thuộc $r$ loại: $n_1$ đồ vật loại thứ nhất, $n_2$ đồ vật loại thứ hai, và cứ thế đến $n_r$ đồ vật loại cuối, với $n_1 + n_2 + \dots + n_r = n$. Các đồ vật cùng loại thì bằng nhau. Khi đó số các hoán vị khác nhau của $n$ đồ vật là
$$ \frac{n!}{n_1! \, n_2! \cdots n_r!}. $$
:::

::: proof
Gọi $W$ là số các hoán vị khác nhau. Gắn nhãn cho các đồ vật của mỗi loại, để $n$ đồ vật trở thành khác nhau. Theo @thm:pmn-orders, các đồ vật có nhãn có $n!$ hoán vị.

Mỗi hoán vị có nhãn cho một hoán vị khi ta bỏ các nhãn. Cố định một hoán vị không có nhãn. Các nhãn của loại thứ nhất có thể gắn vào các đồ vật loại thứ nhất của nó theo $n_1!$ thứ tự, các nhãn của loại thứ hai theo $n_2!$ thứ tự, và cứ thế. Theo @cor:mpr-steps, có đúng $n_1! \, n_2! \cdots n_r!$ hoán vị có nhãn cho hoán vị này. Vậy $n! = W \cdot n_1! \, n_2! \cdots n_r!$. Chia cho tích của các giai thừa.
:::

Một loại chỉ có một đồ vật thêm thừa số $1! = 1$, nên không làm thay đổi kết quả đếm. Với BANANA, $\frac{6!}{1! \, 3! \, 2!} = 60$.

::: example ex:pmn-mississippi (MISSISSIPPI)
Từ MISSISSIPPI có 11 chữ cái: một M, bốn I, bốn S và hai P. Vậy nó có
$$ \frac{11!}{1! \, 4! \, 4! \, 2!} = \frac{39\,916\,800}{1 \cdot 24 \cdot 24 \cdot 2} = 34\,650 $$
hoán vị khác nhau.
:::

::: example ex:pmn-steps (Các xâu gồm R và U)
Có bao nhiêu xâu độ dài 5 có ba chữ cái R và hai chữ cái U?

Theo @thm:pmn-repeats, có $\frac{5!}{3! \, 2!} = \frac{120}{6 \cdot 2} = 10$ xâu. Theo thứ tự từ điển với R trước U, chúng là
$$ RRRUU, \ RRURU, \ RRUUR, \ RURRU, \ RURUR, \ RUURR, \ URRRU, \ URRUR, \ URURR, \ UURRR. $$
Một xâu loại này được xác định khi bạn biết hai vị trí của các chữ cái U. Chương 3 đếm các cách chọn vị trí như vậy, và Chương 4 đọc R là một bước sang phải và U là một bước lên trên.
:::

::: pitfall pit:pmn-divide-wrong (Chỉ chia khi các đồ vật bằng nhau)
Sáu người ngồi thành hàng, và hai người trong số đó là anh em sinh đôi. Jo chia $6!$ cho $2!$ “vì hai anh em sinh đôi trông giống nhau”. Nhưng hai anh em sinh đôi là hai người khác nhau, và việc đổi chỗ hai người cho một cách ngồi khác. Có $6! = 720$ cách ngồi. Chỉ chia khi việc đổi chỗ hai đồ vật cho cùng một kết quả.
:::

::: check chk:pmn-repeats
1. Từ LEVEL có bao nhiêu hoán vị khác nhau?
2. Liệt kê các hoán vị khác nhau của $A, A, B, B, B$, và kiểm tra danh sách của bạn bằng @thm:pmn-repeats.
3. Từ COFFEE có bao nhiêu hoán vị khác nhau?
4. Có bao nhiêu xâu gồm 7 chữ số dùng các chữ số 1, 1, 1, 2, 2, 3, 3?
:::
