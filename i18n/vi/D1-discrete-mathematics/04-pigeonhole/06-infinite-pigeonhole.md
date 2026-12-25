---
title: Nguyên lý chuồng bồ câu vô hạn
source: content/D1-discrete-mathematics/04-pigeonhole/06-infinite-pigeonhole.md
source_hash: "545815db"
translator: agent
reviewed_by: ""
---

Đặt vô hạn vật vào hữu hạn hộp. Khi đó có một hộp nhận vô hạn vật. Đây là dạng vô hạn của nguyên lý. Nó không đếm gì cả, nhưng có cùng hình dạng với @thm:pigeonhole, và nó là bước đầu tiên của lý thuyết Ramsey ở Chương 14.

::: theorem thm:pigeonhole-infinite (Nguyên lý chuồng bồ câu vô hạn)
Cho $A$ là một [[infinite-set|tập vô hạn]], $B$ là một tập [[finite-set|hữu hạn]], và $f : A \to B$ là một hàm. Khi đó có một thớ $f^{-1}(b)$ với $b \in B$ là tập vô hạn.
:::

::: lean thm:pigeonhole-infinite
:::

Đây là **nguyên lý chuồng bồ câu vô hạn**. Nói cách khác: hợp của hữu hạn tập hữu hạn là một tập hữu hạn.

::: proof
Giả sử mọi thớ $f^{-1}(b)$ đều hữu hạn. Các thớ đôi một rời nhau và hợp của chúng là $A$, nên theo @thm:sum-rule, tập $A$ hữu hạn với $\lvert A \rvert = \sum_{b \in B} \lvert f^{-1}(b) \rvert$. Điều này mâu thuẫn với giả thiết $A$ vô hạn.
:::

Chứng minh không chỉ ra thớ nào vô hạn, và thường thì không ai biết. Hãy viết ra các chữ số thập phân của $\pi = 3.14159\ldots$. Có vô hạn vị trí và mười chữ số, nên có một chữ số xuất hiện tại vô hạn vị trí. Vì $\pi$ là số vô tỉ, khai triển thập phân của nó không kết thúc bằng một khối lặp lại, nên có ít nhất hai chữ số xuất hiện vô hạn lần. Nhưng chưa ai chứng minh được rằng chữ số 7 xuất hiện vô hạn lần. Mathlib phát biểu @thm:pigeonhole-infinite dưới tên `Finite.exists_infinite_fiber`.

Với dãy số, định lý được phát biểu như sau.

::: corollary cor:pig-constant-subsequence (Một dãy con hằng)
Cho $(a_n)_{n \ge 1}$ là một dãy chỉ nhận hữu hạn giá trị. Khi đó $(a_n)$ có một dãy con hằng.
:::

::: proof
Áp dụng @thm:pigeonhole-infinite cho ánh xạ $n \mapsto a_n$ từ tập các số nguyên dương vào tập hữu hạn các giá trị. Có một giá trị $v$ với thớ vô hạn $\{n_1 < n_2 < n_3 < \cdots\}$, và $a_{n_1}, a_{n_2}, \dots$ là một dãy con có mọi số hạng bằng $v$.
:::

::: lean cor:pig-constant-subsequence
:::

## Dãy con đơn điệu vô hạn

Định lý Erdős-Szekeres có một dạng vô hạn. Chứng minh của nó dùng @thm:pigeonhole-infinite lặp đi lặp lại, và cách dùng lặp này chính là khuôn mẫu của định lý Ramsey vô hạn ở Chương 14.

::: proposition prop:pig-infinite-monotone (Dãy con đơn điệu vô hạn)
Mọi dãy số thực $(a_n)_{n \ge 1}$ đều có một dãy con tăng ngặt hoặc một dãy con không tăng.
:::

::: proof
Với hai chỉ số $i < j$, ta gọi cặp $(i, j)$ là *lên* nếu $a_i < a_j$, và *xuống* nếu $a_i \ge a_j$. Ta chọn dần từng bước các chỉ số $i_1 < i_2 < \cdots$ và các tập vô hạn $S_0 \supseteq S_1 \supseteq \cdots$.

Bắt đầu với $S_0 = \{1, 2, 3, \dots\}$. Ở bước $k \ge 1$, gọi $i_k$ là phần tử nhỏ nhất của $S_{k-1}$. Mỗi $j$ thuộc $S_{k-1}$ với $j > i_k$ làm cho cặp $(i_k, j)$ là lên hoặc xuống; đây là một ánh xạ từ một tập vô hạn vào một tập gồm hai màu. Theo @thm:pigeonhole-infinite, có một màu, ta gọi là $c_k$, có thớ vô hạn, và ta đặt $S_k$ là thớ đó. Khi đó $S_k \subseteq S_{k-1}$, mọi phần tử của $S_k$ đều lớn hơn $i_k$, và cặp $(i_k, j)$ có màu $c_k$ với mọi $j \in S_k$.

Vì $i_l \in S_{l-1} \subseteq S_k$ với $l > k$, mỗi cặp $(i_k, i_l)$ với $k < l$ đều có màu $c_k$: màu chỉ phụ thuộc vào chỉ số thứ nhất. Bây giờ áp dụng @thm:pigeonhole-infinite thêm một lần nữa, cho ánh xạ $k \mapsto c_k$. Có một màu $c$ bằng màu $c_k$ với vô hạn giá trị $k$, chẳng hạn $k_1 < k_2 < \cdots$. Nếu $c$ là lên thì $a_{i_{k_1}} < a_{i_{k_2}} < \cdots$; nếu $c$ là xuống thì $a_{i_{k_1}} \ge a_{i_{k_2}} \ge \cdots$.
:::

::: lean prop:pig-infinite-monotone
:::

N1 Chương 3 chứng minh cùng sự kiện này bằng các đỉnh, tức các số hạng lớn hơn hoặc bằng mọi số hạng đứng sau, và dùng nó cho định lý Bolzano-Weierstrass. Chứng minh ở đây không dùng thứ tự nào trên tập số thực ngoài việc so sánh hai số hạng, nên nó đúng cho mọi quy tắc gán cho mỗi cặp một trong hai màu. Đó là định lý Ramsey vô hạn cho các cặp, và Chương 14 chứng minh nó theo đúng các bước này.

@thm:erdos-szekeres là một dạng hữu hạn của mệnh đề này, kèm theo một cận: $rs + 1$ số hạng là đủ. Dạng vô hạn không có cận nào để phát biểu. Ở Chương 14, hai dạng này lại gặp nhau trong các số Ramsey.

::: check chk:pig-infinite
1. Chứng minh rằng trong vô hạn số nguyên bất kỳ, có vô hạn số có cùng số dư khi chia cho 7.
2. @thm:pigeonhole-infinite có còn đúng khi $B$ vô hạn không? Hãy cho một ví dụ.
3. Chạy chứng minh của @prop:pig-infinite-monotone qua ba bước với $a_n = (-1)^n/n$. Ta được các màu $c_1, c_2, c_3$ nào, và chứng minh cho dãy con đơn điệu nào?
:::
