---
title: "Ký hiệu tổng sigma"
source: content/S20-sequences-and-series/06-sigma-notation/index.md
source_hash: "529217f3"
translator: agent
reviewed_by: ""
---

Tom muốn viết ra tổng của 20 số chính phương đầu tiên, $1 + 4 + 9 + 16 + \dots + 400$. Nếu viết tất cả các số hạng thì tổng chiếm hết hai dòng. Nếu chỉ viết vài số hạng và ba dấu chấm thì người đọc phải đoán quy tắc. Các nhà toán học viết tổng này trên một dòng ngắn, dưới dạng $\sum_{k=1}^{20} k^2$. Dòng này cho biết mọi số hạng, và nó chính xác. Các phần của nó có nghĩa là gì, và ta tính toán với nó như thế nào?

::: figure fig:sig-opening {fig=s20-sig-opening width=0.9}
Các số chính phương $1, 4, 9, \dots, 400$ biểu diễn bằng 20 cột. Cột ở vị trí $k$ có chiều cao $k^2$. Ký hiệu $\sum_{k=1}^{20} k^2$ nói trên một dòng: cộng chiều cao của cả 20 cột.
:::

Trong @fig:sig-opening, mỗi cột là một số hạng, và ký hiệu $\sum$ cộng tất cả chúng lại. Trong chương này ta học cách đọc và viết các tổng bằng ký hiệu này. Ta đếm các số hạng của một tổng, ta đổi chữ dùng để đếm, và ta chứng minh các quy tắc cho phép tính một tổng dài từ một vài tổng ngắn. Cuối chương, ta gặp các tổng trong đó gần như mọi số hạng đều triệt tiêu nhau.

::: note {for=teachers}
@sec:sig-symbol giới thiệu ký hiệu $\sum$ và chỉ số lấy tổng, và luyện tập việc chuyển giữa một tổng có ba dấu chấm và một tổng viết bằng ký hiệu. @sec:sig-counting đếm các số hạng, định nghĩa tổng rỗng và chỉ ra cách dịch chuyển và đảo ngược chỉ số. @sec:sig-rules chứng minh các quy tắc cho một hằng số, một thừa số, tổng của hai tổng và một khoảng được tách ra, và lưu ý rằng tổng của các tích không phải là tích của các tổng. @sec:sig-known tập hợp các tổng của Chương 3 đến 5 trong ký hiệu mới và kết hợp chúng với các quy tắc. @sec:sig-telescoping chứng minh rằng một tổng các hiệu thì thu gọn được, và chỉ ra rằng tổng và hiệu là hai phép toán ngược nhau. Các lỗi thường gặp là đếm sai số số hạng sau khi dịch chuyển chỉ số và để chữ chỉ số nằm ở ngoài tổng. Hãy yêu cầu học sinh viết ra hai số hạng đầu và số hạng cuối của mọi tổng trước khi tính.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. đọc một tổng viết bằng ký hiệu $\sum$, và viết một tổng có ba dấu chấm dưới dạng này;
2. đếm các số hạng của một tổng, và đổi chỉ số lấy tổng của nó bằng một phép dịch chuyển hoặc một phép đảo ngược;
3. dùng các quy tắc cho hằng số, thừa số, tổng và khoảng được tách ra để tính các tổng từ những tổng đã biết;
4. nhận ra một tổng thu gọn và tính nó bằng cách triệt tiêu các số hạng.

## Kiến thức cần có

Từ Chương 1, bạn cần [[number-sequence|dãy số]], các [[sequence-term|số hạng]] của nó, công thức của [[nth-term|số hạng thứ n]] và [[difference-sequence|dãy hiệu]]. Từ Chương 2, bạn cần [[arithmetic-sequence|cấp số cộng]] và số số hạng của nó trong @prop:ari-count. Từ Chương 3, bạn cần [[sum-of-first-terms|tổng n số hạng đầu]], [[arithmetic-series|tổng của cấp số cộng]] và các công thức của @prop:gau-first-n và @prop:gau-odd. Từ S18, bạn cần tổng của các lũy thừa trong @prop:cmpd-sum.
