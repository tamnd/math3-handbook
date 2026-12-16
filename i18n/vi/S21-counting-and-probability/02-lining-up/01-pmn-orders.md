---
title: "Thứ tự của mọi đồ vật"
source: content/S21-counting-and-probability/02-lining-up/01-pmn-orders.md
source_hash: "721953c5"
translator: agent
reviewed_by: ""
---

Bốn vận động viên $A$, $B$, $C$ và $D$ chạy một cuộc đua, và không có hai người nào về đích cùng lúc. Họ có thể về đích theo bao nhiêu thứ tự?

## Một danh sách theo thứ tự từ điển

Ta liệt kê các thứ tự theo thứ tự từ điển. Các thứ tự bắt đầu bằng $A$ là
$$ ABCD, \ ABDC, \ ACBD, \ ACDB, \ ADBC, \ ADCB. $$
Sau $A$ còn ba vận động viên, và họ có thể về sau theo $3 \cdot 2 \cdot 1 = 6$ thứ tự. Tương tự, có 6 thứ tự bắt đầu bằng $B$, 6 bằng $C$ và 6 bằng $D$. Vậy có $4 \cdot 6 = 24$ thứ tự.

::: definition def:pmn-arrangement (Hoán vị)
Cho $S$ là một tập hữu hạn gồm $n$ đồ vật. Một **hoán vị** của $S$ là một danh sách gồm tất cả $n$ đồ vật của $S$ theo một thứ tự nào đó, mỗi đồ vật xuất hiện đúng một lần.
:::

24 thứ tự của cuộc đua là các hoán vị của $\{A, B, C, D\}$. Các thứ tự của những người khách ở đầu chương là các hoán vị của tập những người khách.

## Số các hoán vị

::: theorem thm:pmn-orders (Số các hoán vị)
Cho $n \ge 1$. Một tập hợp gồm $n$ đồ vật có đúng $n \cdot (n - 1) \cdot (n - 2) \cdots 2 \cdot 1$ hoán vị.
:::

::: proof
Điền $n$ vị trí của danh sách từ trái sang. Vị trí thứ nhất có thể nhận bất kỳ đồ vật nào trong $n$ đồ vật. Với mỗi cách điền $j - 1$ vị trí đầu, vị trí $j$ có thể nhận bất kỳ đồ vật nào chưa được dùng. Có $n - (j - 1)$ đồ vật như vậy, bất kể các lựa chọn trước là gì. Theo @cor:mpr-steps, số danh sách là $n \cdot (n - 1) \cdots (n - (n - 1))$, và thừa số cuối bằng 1.
:::

Chứng minh này cho thấy khuôn mẫu của cả chương. Các phương án ở mỗi vị trí thay đổi theo các vị trí trước, nhưng số phương án thì không. Đây là điều kiện của quy tắc nhân.

::: example ex:pmn-books (Sách trên giá)
Có bao nhiêu thứ tự để đặt 5 cuốn sách khác nhau lên một cái giá?

Các cuốn sách là các đồ vật, và một thứ tự trên giá là một hoán vị. Theo @thm:pmn-orders, có $5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 120$ thứ tự.
:::

::: example ex:pmn-math (Các chữ cái của MATH)
Tập các chữ cái của từ MATH có bao nhiêu hoán vị? Bao nhiêu hoán vị trong số đó bắt đầu bằng nguyên âm A?

Bốn chữ cái khác nhau, nên có $4 \cdot 3 \cdot 2 \cdot 1 = 24$ hoán vị. Nếu A đứng đầu, ba chữ cái còn lại điền ba vị trí còn lại theo thứ tự bất kỳ. Vậy có $3 \cdot 2 \cdot 1 = 6$ hoán vị bắt đầu bằng A. Số này bằng $\frac{1}{4}$ của 24 hoán vị, vì mỗi chữ cái trong 4 chữ cái đứng đầu cùng một số hoán vị.
:::

## Hoán vị và xâu

Một hoán vị của một tập $S$ gồm $n$ đồ vật là một xâu độ dài $n$ từ $S$, như ở @sec:mpr-words, nhưng là một xâu đặc biệt. Một xâu cho phép lặp, còn một hoán vị dùng mỗi đồ vật đúng một lần. Với $S = \{A, B, C\}$, có $3^3 = 27$ xâu độ dài 3, và chỉ 6 xâu trong số đó là hoán vị. 21 xâu còn lại, chẳng hạn $AAB$ hay $CCC$, lặp lại một chữ cái.

::: pitfall pit:pmn-repeats-allowed (Không được lặp)
Lan đếm các thứ tự của ba người khách trên ba cái ghế là $3 \cdot 3 \cdot 3 = 27$, với 3 phương án cho mỗi ghế. Nhưng một người khách đã ngồi ghế thứ nhất thì không thể ngồi cả ghế thứ hai. Sau mỗi ghế, số phương án giảm đi một. Ở mỗi bước, hãy hỏi “còn lại bao nhiêu phương án?”.
:::

::: check chk:pmn-orders
1. Liệt kê các hoán vị của $\{1, 2, 3\}$ theo thứ tự từ điển.
2. 6 vận động viên có thể về đích theo bao nhiêu thứ tự, nếu không có hai người về cùng lúc?
3. Có bao nhiêu hoán vị của các chữ cái của PLANET kết thúc bằng T?
4. Có bao nhiêu xâu độ dài 4 từ $\{a, b, c, d\}$ không phải là hoán vị của tập này?
:::
