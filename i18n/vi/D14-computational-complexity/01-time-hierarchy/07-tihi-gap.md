---
title: "Khoảng trống"
source: content/D14-computational-complexity/01-time-hierarchy/07-tihi-gap.md
source_hash: "f46fd077"
translator: agent
reviewed_by: ""
---

Nếu không có đồng hồ thì định lý phân cấp sai. Có những cận tính được $t$ sao cho thời gian $2^{t(n)}$ không quyết định được nhiều tập hơn thời gian $t(n)$. Kết quả này được ghi công cho B. A. Trakhtenbrot [@trakhtenbrot1964] và A. Borodin [@borodin1972], hai người tìm ra nó một cách độc lập vào năm 1964 và năm 1972.

Với một độ dài $n$ cố định, ta xét $n$ máy đầu tiên trên mọi từ có độ dài $n$. Có $n \, 2^n$ lần chạy như vậy, và mỗi lần chạy có nhiều nhất một thời điểm dừng. Hữu hạn thời điểm để lại những khoảng trống lớn, và ta đặt $t(n)$ ở đầu trái của một khoảng trống.

::: theorem thm:tihi-gap (Định lý khoảng trống) {lean="none: Mathlib chưa có danh sách các thời gian chạy"}
Cho $r \colon \mathbb{N} \to \mathbb{N}$ là một hàm tính được với $r(m) \geq m$. Có một hàm tính được $t$ với $t(n) \geq n + 1$ có tính chất sau với mỗi máy $M$ và mọi từ $x$ trừ một số hữu hạn. Nếu $M$ dừng trên $x$ trong vòng $r(t(|x|))$ bước, thì $M$ dừng trên $x$ trong vòng $t(|x|)$ bước. Đây là [[gap-theorem-complexity|**định lý khoảng trống của Borodin**]].
:::

::: proof
Cố định $n$ và định nghĩa các số $a_0 = n + 1$ và $a_{j+1} = r(a_j) + 1$. Các số này tăng dần, vì $r(a_j) \geq a_j$. Các khoảng $I_j = \{ s : a_j < s \leq r(a_j) \}$ với $j \geq 0$ đôi một rời nhau, và một số khoảng có thể là tập rỗng. Ta gọi $I_j$ là *còn trống* nếu không máy nào trong các máy $M_1, \dots, M_n$ dừng trên một từ có độ dài $n$ sau đúng $s$ bước với $s \in I_j$. Có $n$ máy và $2^n$ từ. Vậy có nhiều nhất $n \, 2^n$ khoảng không còn trống, và một trong các khoảng $I_0, \dots, I_{n 2^n}$ còn trống. Đặt $t(n) = a_j$ với $j$ nhỏ nhất sao cho $I_j$ còn trống.

*Hàm $t$ tính được.* Để kiểm tra $I_j$, chạy các máy $M_1, \dots, M_n$ trên mọi từ có độ dài $n$ trong $r(a_j)$ bước.

*Hàm $t$ có tính chất đã nêu.* Cho $M = M_i$, và cho $x$ là một từ có độ dài $n \geq i$. Khi đó $M$ không dừng trên $x$ sau $s$ bước với $t(n) < s \leq r(t(n))$. Chỉ những từ ngắn hơn $i$ bị loại ra, và có hữu hạn từ như vậy.
:::

@fig:tihi-gap cho thấy cách chọn $t(n)$ với một $n$.

::: figure fig:tihi-gap {fig=d14-tihi-gap width=0.95}
Ba khoảng đầu tiên với $n = 3$ và $r(m) = 2^m$. Trục biểu diễn lôgarit của lôgarit của số bước. Các chấm là những thời điểm mà ba máy của @ex:tihi-gap dừng trên các từ có độ dài $3$. Khoảng thứ ba không chứa chấm nào, nên $t(3)$ là đầu trái của khoảng này.
:::

::: example ex:tihi-gap (Một khoảng trống với $r(m) = 2^m$)
Cho $n = 3$. Ba máy đầu tiên trong danh sách của chúng ta bác bỏ ngay, nên ta lấy ba máy khác thay cho chúng. Giả sử trên tám từ có độ dài $3$, các máy này không bao giờ dừng hoặc dừng sau $4$, $13$ hoặc $64$ bước. Khoảng thứ nhất đi từ $5$ tới $2^4 = 16$ và chứa $13$, nên không còn trống. Khoảng tiếp theo bắt đầu ngay sau $a_1 = 17$ và kết thúc ở $2^{17} = 131\,072$, và khoảng này chứa $64$. Khoảng thứ ba bắt đầu ngay sau $a_2 = 131\,073$ và kết thúc ở $2^{131073}$. Mọi thời điểm dừng đều nhỏ hơn, nên khoảng này còn trống, và $t(3) = 131\,073$.
:::

Gọi $t$ là hàm mà định lý cho với $r(m) = m \, 2^m$. Nếu một máy quyết định $A$ trong thời gian $c \, 2^{t(n)}$, thì cận này không vượt quá $r(t(n))$ với $n \geq c$. Vậy máy cần không quá $t(n)$ bước ở bên ngoài một tập hữu hạn, và với một bảng cho tập hữu hạn này ta được
$$ \mathrm{DTIME}(t) = \mathrm{DTIME}(2^t) . $$ {#eq:tihi-gap-classes}
Nhưng $t(n) \log t(n) = o(2^{t(n)})$. Vậy nếu $2^t$ dựng được theo thời gian, thì @thm:tihi-time-hierarchy sẽ nói rằng hai lớp này khác nhau. Do đó $2^t$ không dựng được theo thời gian, và định lý phân cấp cần điều kiện này.

M. Blum phát hiện vào năm 1967 rằng một tập không nhất thiết có một máy tốt nhất, kể cả khi ta bỏ qua sai khác bởi một hàm tính được cố định bất kỳ [@blum1967]. Chúng tôi phát biểu *định lý tăng tốc của Blum* mà không chứng minh. Với mỗi hàm tính được không giảm $r$ có một tập quyết định được $A$ không có máy tốt nhất. Với mỗi máy $M$ quyết định $A$, có một máy khác $M'$ quyết định $A$ sao cho $r(t'(x)) \leq t(x)$ với mọi $x$ trừ một số hữu hạn. Ở đây $t(x)$ và $t'(x)$ là số bước của $M$ và $M'$ trên $x$. Vậy không phải lúc nào ta cũng có thể nói về “thời gian” mà một tập cần, nhưng lúc nào ta cũng có thể hỏi tập đó có thuộc một lớp cho trước hay không.

::: check chk:tihi-gap
1. Ta được những khoảng $I_0, I_1, I_2$ nào với $n = 2$ và $r(m) = m^2$?
2. Trong @ex:tihi-gap, giả sử các thời điểm dừng là $4$, $100$ và $200\,000$. Bây giờ $t(3)$ bằng bao nhiêu?
3. Vì sao định lý cho phép hữu hạn ngoại lệ?
:::
