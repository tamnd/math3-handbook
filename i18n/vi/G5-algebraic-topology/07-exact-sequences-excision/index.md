---
title: "Dãy khớp và định lý cắt bỏ"
source: content/G5-algebraic-topology/07-exact-sequences-excision/index.md
source_hash: "8d052640"
translator: agent
reviewed_by: ""
---

Chương 6 đã định nghĩa đồng điều kỳ dị và chứng minh rằng nó là một bất biến đồng luân, nhưng chỉ tính được các nhóm của một vài không gian. Mặt cầu $S^2$ là hợp của hai đĩa gặp nhau theo một dải, và các đĩa thì không có đồng điều nào cả. Vậy lớp của $H_2(S^2)$ đến từ đâu? Nó đến từ dải: cắt một chu trình $2$ chiều của mặt cầu dọc theo dải thì để lại một chu trình $1$ chiều trong dải (@fig:exc-opening). Chương này biến nhát cắt đó thành các dãy khớp, và với chúng, chương này tính đồng điều của các mặt cầu, các mặt và nhiều không gian khác.

::: figure fig:exc-opening {fig=g5-exc-opening width=0.8}
Mặt cầu như hai chỏm. Chỏm $U$ phía trên đường tròn $z = -\frac{1}{2}$ và chỏm $V$ phía dưới đường tròn $z = \frac{1}{2}$ chồng lên nhau theo dải $U \cap V$. Một chu trình $2$ chiều $z$ của mặt cầu tách thành $u + v$ với $u$ trong $U$ và $v$ trong $V$, và $\partial u = -\partial v$ là một chu trình $1$ chiều trong dải, chạy quanh dải một lần.
:::

Hai công cụ làm nên công việc này. Công cụ thứ nhất là đại số: một dãy khớp ngắn các phức xích cho một dãy khớp dài trong đồng điều. Công cụ thứ hai là hình học: định lý cắt bỏ, nói rằng đồng điều tương đối không thay đổi khi ta cắt bỏ một tập nằm hẳn bên trong không gian con. Chứng minh của nó cắt các đơn hình kỳ dị thành các mảnh nhỏ bằng phép chia trọng tâm. Cùng nhau, chúng cho dãy Mayer-Vietoris, đồng điều của các mặt cầu ở mọi số chiều, và các định lý cổ điển của Brouwer về điểm bất động, về số chiều và về tập mở.

Mục 7.1 nhắc lại các dãy khớp của nhóm abel và tính đồng điều của $S^2$ bằng phỏng đoán. Mục 7.2 dựng dãy khớp dài, chứng minh bổ đề năm và định nghĩa đồng điều tương đối. Mục 7.3 chứng minh định lý cắt bỏ, giới thiệu các cặp tốt, và chứng minh rằng đồng điều đơn hình và đồng điều kỳ dị trùng nhau, như Mục 6.7 đã hứa. Mục 7.4 tính $\tilde{H}_k(S^n)$ và chứng minh định lý điểm bất động Brouwer cùng tính bất biến của số chiều. Mục 7.5 thiết lập dãy Mayer-Vietoris và tính đồng điều của các mặt, của các tổng nêm và của đường tròn bốn điểm. Mục 7.6 giới thiệu đồng điều địa phương và chứng minh định lý tách Jordan-Brouwer cùng định lý bất biến miền. Mục 7.7 so sánh dãy khớp dài với bổ đề con rắn của A6.

## Mục tiêu

Sau chương này, bạn có thể:

- săn phần tử trên một biểu đồ các dãy khớp, dựng đồng cấu nối và dùng bổ đề năm;
- viết dãy khớp dài của một cặp và của một bộ ba, và tính các nhóm đồng điều tương đối;
- phát biểu và dùng định lý cắt bỏ, và thay một cặp tốt bằng thương của nó;
- tính đồng điều của các mặt cầu, của các phép treo và của các tổng nêm, và chứng minh các định lý của Brouwer về phép co rút và điểm bất động;
- tính đồng điều bằng dãy Mayer-Vietoris, bằng tay cho mặt xuyến, chai Klein và các mặt $M_g$ và $N_h$, và bằng gói Go `mayervietoris` cho các phức đơn hình;
- dùng đồng điều địa phương để phân biệt điểm trong với điểm biên, và áp dụng định lý Jordan-Brouwer và định lý bất biến miền.

## Kiến thức cần có

Từ Chương 6 bạn cần các phức xích, ánh xạ xích và đồng luân xích (@def:shom-chain-complex, @def:shom-chain-map, @prop:shom-chain-homotopy). Bạn cũng cần đồng điều kỳ dị và đồng điều rút gọn (@def:shom-singular, @def:shom-reduced, @thm:shom-h0, @thm:shom-point), tính bất biến đồng luân với toán tử lăng trụ (@prop:shom-prism, @thm:shom-homotopy-invariance), định lý Hurewicz (@thm:shom-hurewicz) và các số Betti (@def:shom-betti). Từ Chương 1 bạn cần [[deformation-retraction|các phép co rút biến dạng]], các đồng luân trên không gian thương (@cor:htpy-quotient-homotopy), nón và phép treo (@prop:htpy-suspension-sphere), và đường tròn bốn điểm. Từ Chương 3 bạn cần các nhóm của các mặt (@prop:svk-surfaces). Từ A2 và A4 bạn cần [[exact-sequence|các dãy khớp]] và [[split-exact-sequence|các dãy khớp chẻ ra]] (@def:quo-exact-sequence, @thm:modh-split). Từ N3 bạn cần [[lebesgue-number|số Lebesgue]] của một phủ mở (@thm:cpt-lebesgue-number).
