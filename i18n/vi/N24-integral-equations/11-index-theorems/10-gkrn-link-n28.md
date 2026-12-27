---
title: "Liên kết: định lý chỉ số Atiyah-Singer"
source: content/N24-integral-equations/11-index-theorems/10-gkrn-link-n28.md
source_hash: "9b42c739"
translator: agent
reviewed_by: ""
---

Mục này nối chương này với cuốn Lý thuyết chỉ số, hiện còn trong kế hoạch. Không có phần nào về sau phụ thuộc vào mục này. Các khẳng định về các toán tử trên đa tạp được phát biểu bằng lời và không có chứng minh.

## Hai loại số {#sec:gkrn-link-numbers}

Định lý $\operatorname{ind} T(a) = -\operatorname{wind} a$ có ở vế trái một con số của giải tích. Nó đếm các nghiệm của một phương trình và các điều kiện đối với vế phải của phương trình đó. Ở vế phải của định lý là một con số của tôpô. Nó không thay đổi khi ta uốn đường cong, và ta có thể tìm nó bằng một cây bút chì. Ta có thể dùng đẳng thức này theo cả hai chiều. Nếu biết đường cong, ta biết rằng một phương trình có nghiệm. Nếu biết các nghiệm, ta biết một điều về một đường cong.

Chứng minh đã cho thấy vì sao một đẳng thức như vậy có thể có. Vế trái không thay đổi nếu ta dời toán tử đi một ít hoặc thay đổi nó bằng một toán tử compact (@cor:gkrn-calkin). Vậy nó chỉ có thể phụ thuộc vào phần của toán tử còn lại trong đại số Calkin, và chỉ phụ thuộc vào lớp của phần này theo các phép biến dạng. Với các toán tử Toeplitz, phần này là ký hiệu, một hàm liên tục từ đường tròn vào $\mathbb{C} \setminus \{0\}$. Các lớp của những hàm này theo các phép biến dạng là các số nguyên.

## Toán tử eliptic {#sec:gkrn-link-elliptic}

Các toán tử vi phân trên một đa tạp đóng $M$, tức là một đa tạp compact và không có biên, có cùng cấu trúc đó. Phần có cấp cao nhất của một toán tử $D$ như vậy cho một hàm trên các cặp (một điểm của $M$, một hướng $\xi \ne 0$ tại điểm này), có giá trị là các ma trận. Hàm này được gọi là *ký hiệu chính*. Toán tử là *eliptic* nếu mọi ma trận này đều khả nghịch. Đây là điều kiện ứng với điều kiện $a$ không có không điểm.

Một toán tử eliptic trên một đa tạp đóng là một toán tử Fredholm giữa các không gian hàm thích hợp. Lý do giống như trong @sec:gkrn-gohberg-krein. Một toán tử có ký hiệu nghịch đảo là một nghịch đảo của $D$ modulo các toán tử compact. Vậy $D$ có một chỉ số, và chỉ số này chỉ phụ thuộc vào lớp của ký hiệu chính theo các phép biến dạng. Câu hỏi số này là gì đã được Michael Atiyah và Isadore Singer trả lời năm 1963 [@atiyahsinger1963]. Chỉ số của $D$ là một số mà tôpô tính được từ ký hiệu chính và từ đa tạp. Trong nhiều trường hợp, nó là một tích phân trên $M$, giống như $\frac{1}{2\pi i} \int \frac{a'}{a} \, dz$ là một tích phân trên đường tròn.

| | chương này | toán tử eliptic |
| --- | --- | --- |
| không gian | đường tròn | một đa tạp đóng $M$ |
| toán tử | $T(a)$ | một toán tử vi phân $D$ |
| ký hiệu | $a(z) \ne 0$ | các ma trận khả nghịch trên các hướng $\xi \ne 0$ |
| nghịch đảo modulo các toán tử compact | $T(1/a)$ | một toán tử có ký hiệu nghịch đảo |
| chỉ số | $-\operatorname{wind} a$ | một con số tôpô của ký hiệu |
| dưới dạng tích phân | $-\frac{1}{2\pi i} \int \frac{a'}{a} \, dz$ | một tích phân trên $M$ |

## Hai ví dụ bằng lời {#sec:gkrn-link-examples}

*Đường tròn.* Toán tử $\frac{d}{d\theta}$ trên các hàm trên đường tròn có hạt nhân gồm các hằng số, và $\frac{d}{d\theta} u = f$ có nghiệm tuần hoàn khi và chỉ khi $\int f \, d\theta = 0$. Vậy chỉ số của nó là $1 - 1 = 0$. Thật ra, mỗi toán tử vi phân eliptic trên một đa tạp đóng có số chiều lẻ đều có chỉ số 0. Các toán tử Toeplitz trên đường tròn không phải là toán tử vi phân. Chúng chứa phép chiếu $P$, và nhờ đó có thể có các chỉ số khác.

*Mặt.* Trên một mặt đóng có $g$ lỗ, có một toán tử eliptic từ các hàm và các dạng bậc 2 vào các dạng bậc 1. Nó được xây dựng từ đạo hàm $d$ và toán tử liên hợp của $d$. Chỉ số của nó là đặc trưng Euler $2 - 2g$. Tích phân trong trường hợp này là tích phân của độ cong, chia cho $2\pi$. Vậy định lý Gauss-Bonnet là một trường hợp đặc biệt của một định lý chỉ số.

Một chứng minh của định lý tổng quát trong cuốn Lý thuyết chỉ số, hiện còn trong kế hoạch, dùng một công thức vết ở vị trí của @thm:gkrn-trace-formula. Ở đó, các sai số compact đến từ phương trình nhiệt trên đa tạp. Ý tưởng là như nhau: hiệu của hai vết không phụ thuộc vào cách chọn nghịch đảo, nên ta có thể chọn nghịch đảo dễ tính nhất.
