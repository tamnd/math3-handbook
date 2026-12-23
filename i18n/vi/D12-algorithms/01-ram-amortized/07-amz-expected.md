---
title: "Chi phí kỳ vọng"
source: content/D12-algorithms/01-ram-amortized/07-amz-expected.md
source_hash: "7982340a"
translator: agent
reviewed_by: ""
---

Các cận khấu hao của chương này đúng với mọi dãy thao tác. Một chi phí kỳ vọng là một cận thuộc loại khác. Nó là một giá trị trung bình, và nó chỉ tốt bằng luật xác suất đứng sau nó. Có hai nguồn của một luật như vậy.

1. Đầu vào là ngẫu nhiên. Chi phí trung bình của @def:amz-average-case lấy trung bình theo một luật trên các đầu vào, và cận chỉ đúng khi các đầu vào tuân theo luật đó.
2. Thuật toán có các lựa chọn ngẫu nhiên. Khi đó chi phí của mỗi đầu vào cố định là một biến ngẫu nhiên, và ta chặn giá trị trung bình của nó với mọi đầu vào. Không cần luật nào trên các đầu vào.

Loại thứ hai mạnh hơn, vì không thể có một đầu vào xấu. Hai loại cho cùng các con số khi thuật toán trước hết xếp đầu vào của nó theo một thứ tự ngẫu nhiên. Ví dụ của mục này cho thấy điều đó.

## Kỷ lục

Một kỷ lục của một dãy $a_1, \dots, a_n$ gồm các số phân biệt là một phần tử $a_k$ lớn hơn $a_1, \dots, a_{k-1}$. Phần tử $a_1$ luôn là một kỷ lục. Dãy 3 1 4 5 2 có các kỷ lục 3, 4 và 5. Việc đếm dựa trên một sự kiện. Phần tử $a_k$ là một kỷ lục đúng khi nó là phần tử lớn nhất trong $k$ phần tử đầu tiên.

::: theorem thm:amz-records (Kỷ lục của một hoán vị ngẫu nhiên) {lean="none: chứng minh cần xác suất để phần tử thứ k của một hoán vị ngẫu nhiên là một kỷ lục, mà thư viện này chưa phát biểu"}
Cho $a_1, \dots, a_n$ là một thứ tự ngẫu nhiên đều của $n$ số phân biệt. Số kỷ lục kỳ vọng là số điều hòa $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$, và do đó nó nằm giữa $\ln(n+1)$ và $1 + \ln n$.
:::

::: proof
Gọi $X_k$ là biến chỉ thị (@def:indicator-variable) của biến cố $a_k$ là một kỷ lục. Trong một thứ tự ngẫu nhiên đều, mỗi phần tử trong $k$ phần tử đầu tiên có cùng khả năng là phần tử lớn nhất trong số chúng, nên $\Pr[X_k = 1] = 1/k$ và $\mathbb{E}[X_k] = 1/k$. Số kỷ lục là $X_1 + \dots + X_n$, và @thm:linearity-expectation-finite cho giá trị trung bình $1 + 1/2 + \dots + 1/n = H_n$. Các cận là @prop:harmonic-log.
:::

Các biến cố $X_k = 1$ thực ra độc lập, nhưng chứng minh không cần điều này. Tính tuyến tính của kỳ vọng đúng với mọi biến ngẫu nhiên. @fig:amz-records so sánh định lý với một mô phỏng.

::: figure fig:amz-records {fig=d12-amz-records width=0.75}
Số kỷ lục trung bình trong $n$ phần tử đầu tiên của 10,000 hoán vị ngẫu nhiên của 50 số (các chấm), và $H_n$ (đường cong). Mỗi giá trị trung bình nằm trong phạm vi 0.05 quanh $H_n$, và $H_{50} \approx 4.50$.
:::

Knuth đếm theo cùng cách số lần phép tìm giá trị lớn nhất thay đổi phần tử tốt nhất hiện thời của nó. Trên một đầu vào ngẫu nhiên, điều này xảy ra trung bình $H_n - 1$ lần [@knuth1968, Section 1.2.10].

## Bài toán tuyển dụng

Một công ty cần một nhân viên văn phòng mới. Một công ty môi giới gửi tới $n$ ứng viên, mỗi ngày một người, theo một thứ tự mà nó chọn. Công ty phỏng vấn mỗi ứng viên với chi phí $c_i$. Nếu ứng viên giỏi hơn nhân viên hiện thời, công ty sa thải nhân viên đó và tuyển ứng viên với chi phí $c_h$, lớn hơn $c_i$ rất nhiều. Các lần tuyển là các kỷ lục của thứ tự các ứng viên, và tổng chi phí là $n c_i + c_h R$, trong đó $R$ là số kỷ lục [@cormen2022, Section 5.1].

Trong trường hợp xấu nhất, các ứng viên đến từ người kém nhất đến người giỏi nhất, và $R = n$. Nếu công ty môi giới gửi họ theo một thứ tự ngẫu nhiên thì $\mathbb{E}[R] = H_n$ theo @thm:amz-records. Đây là một cận cho trường hợp trung bình, và nó sai nếu công ty môi giới không ngẫu nhiên.

Công ty có thể làm cho cận này an toàn. Nó xin danh sách của cả $n$ ứng viên trước, xếp danh sách theo một thứ tự ngẫu nhiên đều, rồi phỏng vấn họ theo thứ tự đó. Giờ thứ tự là ngẫu nhiên dù công ty môi giới gửi danh sách nào, và chi phí kỳ vọng là $n c_i + c_h H_n$ với mọi đầu vào. Đây là $n c_i + O(c_h \log n)$, so với $n c_i + c_h n$ trong trường hợp xấu nhất. Lựa chọn ngẫu nhiên chuyển xác suất từ đầu vào sang thuật toán.

::: pitfall pit:amz-expected-not-always (Một giá trị trung bình không phải là một cận cho mỗi lần chạy)
Một chi phí kỳ vọng $O(\log n)$ lần tuyển không nói rằng mỗi lần chạy có $O(\log n)$ lần tuyển. Với xác suất $1/n!$, thứ tự ngẫu nhiên là thứ tự xấu nhất, và lần chạy đó có $n$ lần tuyển. Chỉ có giá trị trung bình là nhỏ.
:::

::: check chk:amz-expected
1. Hãy liệt kê các kỷ lục của 2 7 1 8 2 8 1 8, trong đó các phần tử bằng nhau không được tính là kỷ lục. Số kỷ lục là bao nhiêu?
2. Với $n = 4$, tính $H_4$ và liệt kê các thứ tự của 1, 2, 3, 4 có đúng 4 kỷ lục và có đúng 1 kỷ lục.
3. Chi phí kỳ vọng nào trong hai chi phí kỳ vọng của bài toán tuyển dụng đúng nếu công ty môi giới gửi các ứng viên từ người kém nhất đến người giỏi nhất?
:::
