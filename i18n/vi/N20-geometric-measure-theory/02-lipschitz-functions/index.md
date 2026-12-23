---
title: "Hàm Lipschitz và định lý Rademacher"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/index.md
source_hash: "da39cd3a"
translator: agent
reviewed_by: ""
---

Hãy vo một tờ giấy thành một viên tròn rồi mở nó ra. Tờ giấy có nhiều nếp gấp, nhưng nó phẳng ở gần hầu hết mọi điểm của nó. Một ánh xạ không kéo giãn khoảng cách nào quá một nhân tử cố định cũng giống tờ giấy này: tại hầu hết mọi điểm, nó trông như một ánh xạ tuyến tính.

Đó là định lý Rademacher. Nhờ định lý này, ánh xạ Lipschitz là loại ánh xạ thích hợp cho hình học với độ đo. Chúng dễ mở rộng, chúng ổn định khi lấy giới hạn, và phép tính vi phân dùng được cho chúng hầu khắp nơi. Từ “hầu” là cần thiết. @fig:lipf-opening cho thấy một hàm tuyến tính trên mỗi đường thẳng qua một điểm, nhưng không khả vi tại điểm đó.

::: figure fig:lipf-opening {fig=n20-lipf-opening width=0.95}
(a) Đồ thị của $g(x, y) = \frac{x^2 y}{x^2 + y^2}$ trên hình tròn đơn vị. Nó gồm các đường thẳng qua gốc tọa độ. (b) Độ dốc của $g$ tại $0$ theo hướng có góc $\theta$, bằng $\cos^2 \theta \sin \theta$. Với một hàm tuyến tính có độ dốc $0$ tại các góc $0$ và $\frac{\pi}{2}$, đường cong sẽ là đường nét đứt.
:::

Người ta biết gì về tập có độ đo không còn lại? Trên đường thẳng, mọi tập có độ đo không đều nằm trong tập xấu của một hàm Lipschitz nào đó. Trong mặt phẳng, điều này sai đối với các hàm thực.

Ba định lý nữa biến ánh xạ Lipschitz thành công cụ. Một ánh xạ Lipschitz trên một tập con mở rộng được với cùng hằng số Lipschitz. Nó bằng một ánh xạ lớp $C^1$ ở ngoài một tập có độ đo nhỏ. Và ở nơi đạo hàm của nó là đơn ánh, nó tách thành một số đếm được các mảnh tuyến tính sai khác một nhân tử $t > 1$ tùy chọn.

## Mục tiêu

Sau chương này bạn có thể:

- mở rộng một hàm Lipschitz thực từ một tập con bất kỳ của một không gian mêtric;
- mở rộng một ánh xạ Lipschitz giữa các không gian Euclid với cùng hằng số Lipschitz;
- chứng minh định lý Rademacher bằng hai cách, và từ đó chứng minh định lý Stepanov;
- mở rộng một hàm lớp $C^1$ từ một tập đóng bằng các hình lập phương Whitney;
- thay một ánh xạ Lipschitz bằng một ánh xạ lớp $C^1$ ở ngoài một tập có độ đo nhỏ;
- cắt một ánh xạ Lipschitz có đạo hàm đơn ánh thành các mảnh tuyến tính sai khác một nhân tử $t$;
- nói được người ta biết gì về tập có độ đo không trong định lý Rademacher.

## Kiến thức cần có

Từ N9: định lý Rademacher cho các hàm thực trên $\mathbb{R}^m$ (@prop:phj-rademacher). Từ N11: đạo hàm yếu (@def:esb-weak-derivative) và bất đẳng thức Morrey (@thm:esm-morrey). Từ N6: tính chính quy của độ đo Borel (@thm:rmk-regular), định lý Egorov (@thm:mfn-egorov), bổ đề phủ Vitali (@thm:ldiff-vitali-lemma), điểm Lebesgue (@thm:ldiff-lebesgue-differentiation) và điểm mật độ (@thm:ldiff-density). Cũng từ N6: định lý cơ bản của giải tích (@thm:ldiff-ftc), hội tụ bị trội (@thm:mct-dominated) và định lý Tonelli (@thm:fub-tonelli). Từ A2: căn bậc hai của một toán tử dương (@thm:spec-square-root).

Chuẩn $|\cdot|$ trên $\mathbb{R}^n$ và trên $\mathbb{R}^N$ là chuẩn Euclid. Với một ma trận, $|M|$ là giá trị lớn nhất của $|Mv|$ trên các vectơ đơn vị $v$. Chữ $n$ hoặc $m$ là số chiều của không gian nguồn, và $N \ge 1$ là số chiều của không gian đích. Ta viết $B(x, r)$ và $\overline{B}(x, r)$ cho hình cầu mở và hình cầu đóng, và $\overline{B}(x, 0) = \{x\}$. Độ đo Lebesgue của một tập $A$ là $|A|$. Với một tập không đo được, $|A|$ là độ đo ngoài. Một mệnh đề đúng tại hầu hết mọi điểm của một tập $A$ bất kỳ nếu các điểm của $A$ mà tại đó nó sai tạo thành một tập có độ đo $0$. Khoảng cách từ một điểm $x$ đến một tập khác rỗng $F$ là $d(x, F)$.
