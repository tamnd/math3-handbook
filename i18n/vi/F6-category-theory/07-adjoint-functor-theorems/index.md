---
title: Các định lý hàm tử liên hợp
source: content/F6-category-theory/07-adjoint-functor-theorems/index.md
source_hash: "804940be"
translator: agent
reviewed_by: ""
---

Chương 6 đã chứng minh rằng một liên hợp phải bảo toàn giới hạn. Chương này hỏi điều ngược lại: nếu một hàm tử bảo toàn giới hạn, thì nó có liên hợp trái không? Câu trả lời nói chung là không. @fig:aft-question cho thấy một hàm tử bảo toàn mọi giới hạn nhưng không có liên hợp trái, từ phạm trù đối của phạm trù các số thứ tự đến phạm trù có một vật.

::: figure fig:aft-question {fig=f6-aft-question width=0.85}
Một hàm tử bảo toàn giới hạn nhưng không có liên hợp trái. Các số thứ tự tạo thành một phạm trù $\mathsf{Ord}$, với một cấu xạ từ $\alpha$ đến $\beta$ khi $\alpha \le \beta$. Bên trái: phạm trù đối $\mathsf{Ord}^{\mathrm{op}}$, với các số thứ tự $0$, $1$, $2$, $\omega$, $\omega + 1$ và một mũi tên từ mỗi số đến số nhỏ hơn liền trước nó. Hình cũng cho thấy hàm tử $G$ từ $\mathsf{Ord}^{\mathrm{op}}$ đến phạm trù $\mathbf{1}$ có một vật $\ast$, và liên hợp trái bị thiếu, vẽ nét đứt, liên hợp này sẽ gửi $\ast$ đến một số thứ tự lớn nhất. Bên phải: các phần cắt $\{0, 1, \dots, n\}$ của $\mathsf{Ord}^{\mathrm{op}}$ với $n \le 4$, mỗi phần cắt có vật đầu $n$ được đánh dấu. Vật đầu dịch lên khi $n$ tăng, và bản thân $\mathsf{Ord}^{\mathrm{op}}$ không có vật đầu. Chương trình xét mỗi phần cắt với $n \le 8$. Nó kiểm tra rằng mỗi tập con khác rỗng có một cận dưới lớn nhất, là phần tử lớn nhất của tập con đó, và rằng $n$ là vật duy nhất có một cấu xạ đến mọi vật. Nó cũng kiểm tra rằng một tập các vật là đầu yếu khi và chỉ khi nó chứa $n$.
:::

Khó khăn trong @fig:aft-question là cỡ. Phạm trù $\mathsf{Ord}^{\mathrm{op}}$ có mọi giới hạn, nhưng nó quá lớn để có một vật đầu. Freyd đã tìm ra điều kiện bổ sung cần thiết, một chặn về cỡ gọi là điều kiện tập nghiệm, và ông chứng minh rằng điều kiện đó là đủ [@freyd1964]. Với điều kiện này, một hàm tử từ một phạm trù đầy đủ có liên hợp trái khi và chỉ khi nó bảo toàn giới hạn. Đây là định lý hàm tử liên hợp tổng quát. Một dạng thứ hai, định lý hàm tử liên hợp đặc biệt, thay điều kiện tập nghiệm bằng các điều kiện chỉ trên phạm trù.

Các định lý này cho các vật tự do mà không cần một phép dựng. Nhóm tự do tồn tại vì hàm tử quên của các nhóm bảo toàn giới hạn và một nhóm sinh bởi một tập $S$ có nhiều nhất $\max(|S|, \aleph_0)$ phần tử. Không cần đến các từ rút gọn. Compact hóa Stone-Čech tồn tại vì các không gian Hausdorff compact có mọi giới hạn và một không gian Hausdorff có một tập trù mật $D$ có nhiều nhất $2^{2^{|D|}}$ điểm. Các định lý này cũng xác định khi nào một hàm tử vào $\mathsf{Set}$ là biểu diễn được. Một số hàm tử không thỏa mãn điều kiện về cỡ: các đại số Boole đầy đủ không có vật tự do, theo một định lý của Gaifman và Hales [@gaifman1964; @hales1964].

Một gói Go `aft` tính các trường hợp hữu hạn. Nó tìm liên hợp trái của một ánh xạ giữa các dàn hữu hạn bảo toàn các cận dưới lớn nhất, dưới dạng vật đầu của mỗi phạm trù dấu phẩy, và tìm vật đầu của một tiền thứ tự hữu hạn từ một tập đầu yếu. Nó cũng liệt kê các nhóm con của một nhóm hữu hạn được sinh bởi các ánh xạ từ một tập hữu hạn, một tập nghiệm ở dạng hữu hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao một hàm tử bảo toàn giới hạn không nhất thiết có liên hợp trái, với các ví dụ là các số thứ tự và các đại số Boole đầy đủ;
- định nghĩa tập đầu yếu, phạm trù dấu phẩy và điều kiện tập nghiệm, và tìm tập nghiệm cho các hàm tử quên của đại số;
- chứng minh rằng một phạm trù đầy đủ có một tập đầu yếu thì có một vật đầu, và rằng một phạm trù nhỏ đầy đủ là một tiền thứ tự;
- phát biểu và chứng minh định lý hàm tử liên hợp tổng quát, và dùng nó để dựng các nhóm tự do, các abel hóa và compact hóa Stone-Čech;
- định nghĩa vật con, phạm trù lũy thừa tốt và tập đối tách, và xác định chúng trong $\mathsf{Set}$, $\mathsf{Grp}$, các không gian vectơ và các không gian Hausdorff compact;
- phát biểu và chứng minh định lý hàm tử liên hợp đặc biệt, và dùng đoạn $[0, 1]$ để dựng compact hóa Stone-Čech thêm một lần nữa;
- xác định khi nào một hàm tử vào $\mathsf{Set}$ là biểu diễn được, và tính liên hợp trái của các ánh xạ giữa các dàn hữu hạn bằng một chương trình.

## Kiến thức cần có

Từ Chương 1, bạn cần [[locally-small-category|phạm trù nhỏ địa phương]], [[preorder|tiền thứ tự]] và [[monomorphism|đơn cấu]]. Từ Chương 4, bạn cần [[representable-functor|hàm tử biểu diễn được]] và [[category-of-elements|phạm trù các phần tử]]. Từ Chương 5, bạn cần [[initial-object|vật đầu]], [[categorical-product|tích]], [[equalizer|bộ cân bằng]], [[pullback-square|tích thớ]] và [[complete-category|phạm trù đầy đủ]]. Từ Chương 6, bạn cần [[adjunction|phép liên hợp]], [[universal-arrow|mũi tên phổ dụng]] và sự kiện liên hợp phải bảo toàn giới hạn. Từ A3, bạn cần [[free-group|nhóm tự do]] (A3, Chương 11). Từ F3, bạn cần [[cardinal-exponentiation|lũy thừa của bản số]] và [[aleph|các aleph]] (F3, Chương 6). Từ G1, bạn cần định lý Tychonoff (G1, @thm:tych-tychonoff), [[top-compact-space|không gian compact]] và [[stone-cech-compactification|compact hóa Stone-Čech]] (G1, Chương 5 và 9).
