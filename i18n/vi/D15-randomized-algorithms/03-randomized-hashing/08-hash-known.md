---
title: "Những gì đã biết"
source: content/D15-randomized-algorithms/03-randomized-hashing/08-hash-known.md
source_hash: "40724374"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả chặt hơn mà không chứng minh, mỗi kết quả trong mô hình của nó. Ở đây $n$ là số khóa, và “kỳ vọng” lấy theo lựa chọn ngẫu nhiên của các hàm băm.

*Địa chỉ mở.* D12, Chương 4, giữ các khóa trong một bảng và dò các ô của một khóa theo một thứ tự cố định. Với băm đều, một phép tìm kiếm một khóa không có trong bảng làm nhiều nhất $1/(1 - \alpha)$ lần dò theo kỳ vọng ở mức tải $\alpha$ (@thm:dst-open-addressing). Với $1 - \alpha = \delta$, mỗi phép chèn cuối cùng tốn khoảng $1/\delta$ lần dò, và năm 1985 Yao phỏng đoán rằng không phương pháp tham lam nào làm tốt hơn. Một phương pháp tham lam đặt mỗi khóa vào ô trống đầu tiên trong dãy dò của nó, và các khóa không bao giờ chuyển chỗ sau khi được chèn. Farach-Colton, Krapivin và Kuszmaul [@farachcoltonkrapivinkuszmaul2024] bác bỏ phỏng đoán này bằng một phương pháp tham lam, băm phễu (funnel hashing), trong đó mỗi phép chèn làm $O(\log^2 \delta^{-1})$ lần dò theo kỳ vọng nếu $\delta > O(1/n^{o(1)})$. Họ cũng chứng minh rằng không phương pháp tham lam nào làm tốt hơn, sai khác một thừa số hằng số.

*Dò tuyến tính với tính độc lập hạn chế.* Dò tuyến tính dò các ô $h(x), h(x) + 1, h(x) + 2, \dots$ theo môđun cỡ $r$ của bảng, và phép phân tích cổ điển của nó giả thiết các hàm ngẫu nhiên hoàn toàn. Pagh, Pagh và Ružić [@paghpaghruzic2009] chứng minh hai điều về các họ yếu hơn. Thứ nhất, một họ độc lập $5$-bộ với các giá trị gần đều là đủ. Với nó, $n$ phép chèn vào một bảng rỗng ở một mức tải cố định $n/r < 1$ làm $O(n)$ lần dò theo kỳ vọng. Thứ hai, họ $((ax + b) \bmod p) \bmod r$ của @thm:dst-universal là không đủ. Với $r = \lceil p/2 \rceil$, có một tập gồm nhiều nhất $r/2$ khóa mà việc chèn chúng tốn $\Omega(r \log r)$ lần dò theo kỳ vọng.

*Băm chim cu với một kho phụ.* Trong @thm:hash-cuckoo, $n$ phép chèn buộc phải băm lại với xác suất $O(1/n)$, và @exr:hash-cuckoo-tight cho thấy bậc này là đúng. Kirsch, Mitzenmacher và Wieder [@kirschmitzenmacherwieder2010] thêm một kho phụ (stash), tức là một danh sách khóa nhỏ thêm vào mà phép tra cứu cũng đọc. Mô hình của họ có các hàm ngẫu nhiên hoàn toàn và hai bảng, mỗi bảng gồm $(1 + \varepsilon)n$ ô. Một khóa không được đặt xong sau $C \log n$ lần chuyển, với một hằng số $C$ đủ lớn, đi vào kho phụ. Với mỗi hằng số $s \ge 1$, kho phụ cuối cùng có ít nhất $s$ khóa với xác suất $O(n^{-s})$. Vậy một kho phụ gồm $s$ ô thất bại với xác suất $O(n^{-s-1})$, và một phép tra cứu đọc $2 + s$ ô. Aumüller, Dietzfelbinger và Woelfel [@aumullerdietzfelbingerwoelfel2012] chứng minh cùng cận $O(n^{-s-1})$ cho một họ hàm tường minh. Các hàm của họ này được tính trong thời gian $O(s)$, và chúng được dựng từ các họ độc lập từng đôi. Với $s = 0$, cùng cận $O(1/n)$ đó áp dụng cho băm chim cu thông thường.

*Nhiều lựa chọn hơn.* Fotakis, Pagh, Sanders và Spirakis [@fotakisetal2005] cho mỗi khóa $d$ ô trong một bảng gồm $(1 + \varepsilon)n$ ô, với các hàm ngẫu nhiên hoàn toàn. Một phép tra cứu đọc nhiều nhất $d$ ô. Với $0 < \varepsilon < 1/5$ và $d \ge 5 + 3\ln(1/\varepsilon)$, họ chèn một khóa dọc theo một đường ngắn nhất các lần chuyển, tìm được bằng phép tìm kiếm theo chiều rộng. Việc này mất thời gian kỳ vọng $(1/\varepsilon)^{O(\ln d)}$ cho mỗi khóa. Vậy bảng có thể gần đầy, trong khi hai bảng của @thm:hash-cuckoo luôn đầy chưa tới một nửa.

Vậy cho mỗi khóa nhiều ô hơn, hoặc thêm một kho phụ nhỏ, thì tiết kiệm bộ nhớ, nhưng khi đó một phép tra cứu đọc nhiều ô hơn.

*Phần tiếp theo.* Chương 4 dùng một loại phép băm khác. Nó ánh xạ cả một đối tượng, như một tệp dài hay một đa thức, tới một số ngắn, sao cho hai đối tượng khác nhau nhận cùng một số chỉ với xác suất nhỏ.

::: pitfall pit:hash-known-model (Một cận được phát biểu chỉ đúng trong mô hình của nó)
Mỗi cận ở trên có mô hình riêng của nó. Cận của Farach-Colton, Krapivin và Kuszmaul là trường hợp xấu nhất trên các phép chèn của một kỳ vọng trên các lần dò, ở mức đầy $1 - \delta$. Cận của Kirsch, Mitzenmacher và Wieder cần các hàm ngẫu nhiên hoàn toàn, còn kết quả của Aumüller, Dietzfelbinger và Woelfel đúng cho một họ tường minh. Đừng dùng một cận cho một họ hay một mức tải mà nguồn của nó không nói tới.
:::

::: check chk:hash-known

1. Một bảng với kho phụ cỡ $s = 3$ chứa $n = 10^6$ khóa trong mô hình của Kirsch, Mitzenmacher và Wieder. Xác suất thất bại có bậc bao nhiêu?
2. Vì sao kết quả của Pagh, Pagh và Ružić không mâu thuẫn với @thm:dst-chaining, định lý cho thấy phép nối chuỗi rẻ với họ của @thm:dst-universal?
:::
