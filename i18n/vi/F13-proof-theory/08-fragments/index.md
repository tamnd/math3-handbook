---
title: "Các mảnh của số học"
source: content/F13-proof-theory/08-fragments/index.md
source_hash: "f1492f85"
translator: agent
reviewed_by: ""
---

Hãy hỏi một người bạn phép quy nạp là gì, và bạn sẽ sớm được nghe về các quân domino. Quân đầu tiên đổ, mỗi quân làm đổ quân kế tiếp, nên tất cả đều đổ. Hình ảnh này hay, nhưng nó giấu đi một điều: mỗi quân domino mang một mệnh đề, và hình ảnh ấy không nói trên quân domino viết gì.

Đôi khi mệnh đề là một phép tính nhỏ, chẳng hạn $0 + 7 = 7$. Bạn kiểm tra được nó trong một giây. Đôi khi nó nói rằng có một số nào đó tồn tại, chẳng hạn một số $y$ với $y = 2^{70}$. Để kiểm tra điều này, bạn cần một phép tìm kiếm. Và đôi khi mệnh đề nói về vô hạn số cùng một lúc. Khi đó không phép kiểm tra hữu hạn nào là đủ. Số học Peano cho phép mọi mệnh đề này có mặt trên các quân domino của nó. Trong chương này, ta hỏi còn lại gì khi chỉ những mệnh đề đơn giản hơn được phép.

@fig:frag-opening cho thấy bốn định lý, cùng với mệnh đề mà một chứng minh bằng quy nạp đặt lên quân domino mang số $x$ hoặc $y$. Các lượng từ được đánh dấu, vì chúng là thứ mà ta đếm.

::: figure fig:frag-opening {fig=f13-frag-opening width=1.0}
Bốn định lý và các công thức quy nạp của chúng. Các ký hiệu được đánh dấu là các lượng từ. Từ trên xuống dưới: không có lượng từ nào, hai lượng từ có cận, một lượng từ không có cận, và “với mọi” đứng trước “tồn tại”. Ở dòng thứ hai, $y$ khác 0.
:::

Câu trả lời là một cái thang gồm các lý thuyết. Trên bậc mang số $n$, phép quy nạp được phép dùng cho các công thức có $n$ lượng từ luân phiên nhau. Cái thang này có một hình dạng chính xác. @sec:frag-principles dựng các bậc thang và so sánh ba nguyên lý: quy nạp, nguyên lý số nhỏ nhất và thu thập. @sec:frag-isigma-one chỉ ra rằng bậc thứ nhất đã chứa toàn bộ số học đệ quy nguyên thủy. @sec:frag-free-cut tìm một dạng chuẩn cho các chứng minh trong đó phép quy nạp là một quy tắc, và @sec:frag-parsons đọc ra các chương trình từ dạng chuẩn ấy. Vậy các hàm mà bậc thứ nhất chứng minh là toàn phần chính là các hàm đệ quy nguyên thủy.

Sau đó ta leo lên. Trong @sec:frag-consistency, mỗi bậc chứng minh rằng bậc ngay dưới nó phi mâu thuẫn, và trong @sec:frag-functions, ta tính xem các hàm của mỗi bậc có thể tăng nhanh đến đâu. @sec:frag-outlook hỏi cái thang này có ý nghĩa gì đối với chương trình Hilbert, và @sec:frag-computing có các chương trình máy tính.

## Mục tiêu

Sau chương này bạn có thể:

- tìm lớp của một công thức trong hệ thống phân cấp số học, và nói một lượng từ bị chặn có giá bao nhiêu;
- biến một phép quy nạp thành một lần dùng nguyên lý số nhỏ nhất và ngược lại, mà không cần công thức thuộc lớp cao hơn;
- định nghĩa một hàm bằng đệ quy trong một lý thuyết chỉ có $+$ và $\cdot$;
- nói những phép cắt nào khử được khi phép quy nạp là một quy tắc, và những phép cắt nào phải ở lại;
- đọc ra một hàm đệ quy nguyên thủy từ một chứng minh với quy nạp $\Sigma_1$;
- chứng minh rằng mỗi mảnh chứng minh tính phi mâu thuẫn của mảnh ngay dưới nó, và rằng $\mathsf{PA}$ không có một danh sách tiên đề hữu hạn nào;
- tìm mảnh đầu tiên chứng minh rằng một hàm tăng nhanh cho trước là toàn phần.

## Kiến thức cần có

Từ F2 bạn cần số học Peano và các công thức bị chặn (@def:pa-peano-arithmetic, @def:pa-delta-zero), hàm $\beta$ (@thm:inc-beta) và định lý bất toàn thứ hai. Từ F5 bạn cần các hàm đệ quy nguyên thủy và hàm Ackermann (@def:prec-ackermann). Từ tập này bạn cần $\mathsf{PRA}$ cùng với những gì nó biết về các chứng minh (@def:hilp-pra, @def:hilp-contains-pra), và phép tính dãy suy diễn với phép khử cắt (@def:focl-calculus, @thm:focl-cut-elimination). Mục 8.5 còn dùng định nghĩa của hàm toàn phần chứng minh được (@def:ptot-provably-total). Chỉ @sec:frag-functions cần phép tính vô hạn của Chương 4 và các cận của Chương 5.

Nếu bạn muốn đến định lý của Parsons, Mints và Takeuti càng sớm càng tốt, hãy đọc các mục từ 8.1 đến 8.5. Khi đọc lần đầu, bạn có thể bỏ qua chứng minh của @thm:frag-pra-in-isigma.
