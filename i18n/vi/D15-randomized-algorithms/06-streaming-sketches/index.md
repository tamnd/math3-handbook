---
title: "Luồng dữ liệu và bản phác thảo"
source: content/D15-randomized-algorithms/06-streaming-sketches/index.md
source_hash: "ef21d974"
translator: agent
reviewed_by: ""
---

Một bộ định tuyến thấy hàng tỷ gói tin, và một máy tìm kiếm thấy hàng tỷ truy vấn. Mỗi phần tử chỉ đi qua một lần, và không có chỗ để giữ tất cả. Dù vậy, ta vẫn muốn có những con số về cả luồng dữ liệu: có bao nhiêu phần tử phân biệt, phần tử nào xuất hiện nhiều, các số đếm chênh lệch nhau đến đâu. Chương này chỉ ra rằng vài số ngẫu nhiên, được chọn trước khi luồng bắt đầu, trả lời các câu hỏi như vậy trong một bộ nhớ chỉ tăng như lôgarit của số phần tử có thể có. Chương cũng chỉ ra rằng nếu không có đồng xu thì cũng những câu hỏi đó có thể cần bộ nhớ tuyến tính theo số phần tử có thể có.

@fig:skch-space so sánh bộ nhớ của phép đếm chính xác với bộ nhớ của các phương pháp trong chương này. Bảng chính xác tăng như $n$, số phần tử có thể có. Các bản phác thảo tăng như $\log n$.

::: figure fig:skch-space {fig=d15-skch-space width=0.8}
Số bit bộ nhớ theo số $n$ các phần tử có thể có, với các luồng có độ dài $N = 2^{32}$, trên các trục lôgarit. Bảng chính xác giữ $33$ bit cho mỗi phần tử. Đường nét đứt là cận dưới của @prop:skch-deterministic-lower cho các ước lượng tất định của $F_0$. Bản phác thảo AMS, Count-Min và Misra-Gries dùng các tham số $\varepsilon = 0.1$ và $\delta = 0.01$ của @sec:skch-ams, @sec:skch-count-min và @sec:skch-misra-gries.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa một luồng, vectơ tần số của nó và các mômen $F_0$, $F_1$ và $F_2$ của nó;
- chứng minh rằng một thuật toán tất định cần $\Omega(n)$ bit để tính $F_0$ một cách chính xác hoặc trong phạm vi thừa số $1.1$;
- chứng minh rằng các dấu ngẫu nhiên từ một họ độc lập 4-bộ ước lượng được $F_2$, và đếm số bit của bản phác thảo AMS;
- dựng bản phác thảo Count-Min và Count Sketch, và phát biểu chính xác mỗi bản bảo đảm điều gì;
- chạy bản tóm tắt của Misra và Gries, và chứng minh cận của nó mà không cần đồng xu;
- ước lượng $F_0$ từ $k$ giá trị băm nhỏ nhất, bằng phân phối của một thống kê thứ tự;
- chứng minh rằng giá trị báo của bộ đếm Morris có trung bình $n$ sau $n$ phần tử, và chặn số bit của nó.

## Kiến thức cần có

Từ Chương 2, bạn cần mẹo trung vị (@prop:bins-median-trick) và cận Chernoff (@thm:bins-chernoff). Từ Chương 3, bạn cần các họ đa thức độc lập $k$-bộ (@prop:hash-polynomial). Từ D12, Chương 4, bạn cần các [[universal-hashing|họ phổ quát]] (@thm:dst-universal). Từ D4, Chương 11, bạn cần tính độc lập $k$-bộ (@def:drnd-k-wise) và các bit độc lập từng đôi (@prop:drnd-pairwise-bits). Từ xác suất, bạn cần tính tuyến tính của kỳ vọng (@thm:linearity-expectation), phương sai của một tổng (@thm:variance-of-sum), bất đẳng thức Markov (@thm:markov-inequality), bất đẳng thức Chebyshev (@thm:chebyshev-inequality) và phân phối beta (@def:beta-law, @prop:cl-beta-function). Bạn cần định nghĩa của một trường và máy RAM theo từ của D12, Chương 1.
