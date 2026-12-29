---
title: "Logic nội tại và ngữ nghĩa Kripke-Joyal"
source: content/F10-topos-theory/06-internal-logic/index.md
source_hash: "0492a499"
translator: agent
reviewed_by: ""
---

Chương 5 đã dựng một topos từ các mũi tên và các biểu đồ. Chương này viết các công thức có biến về các vật của một topos, và đọc mỗi công thức như một vật con. Hàm $x$ trên một đường thẳng, trong @fig:intl-opening, là ví dụ đầu tiên. Nó bằng không tại một điểm và khả nghịch ở mọi chỗ khác, và trên mỗi tập mở chứa $0$, công thức “$x = 0$ hoặc $x$ khả nghịch” không đúng.

::: figure fig:intl-opening {fig=f10-intl-opening width=0.9}
Hàm $x$ trên đường thẳng $\mathbb{R}$. Trên một tập mở không chứa $0$, nó có nghịch đảo. Nó chỉ bằng không tại điểm $0$, và không có tập mở nào chỉ gồm một điểm. Trên mỗi khoảng mở chứa $0$, nó không bằng không và cũng không khả nghịch. Chương trình vẽ đồ thị và kiểm tra rằng $x$ có một không điểm trong mỗi khoảng chứa $0$, và rằng không có khoảng nào trong số đó mà trên đó $x$ bằng không.
:::

Mục 6.1 tính ví dụ này bằng tay. Mục 6.2 định nghĩa ngôn ngữ của một topos và phép diễn giải của nó, và Mục 6.3 cho các quy tắc của Kripke và Joyal về chân lý tại một giai đoạn. Mục 6.4 phát biểu các quy tắc suy diễn, có ngữ cảnh để một kiểu có thể rỗng. Mục 6.5 chứng minh rằng các quy tắc là đúng đắn, và rằng luật bài trung đúng trong một topos khi và chỉ khi topos đó là topos Boole. Mục 6.6 chứng minh lại một số sự kiện của Chương 5 bằng các phần tử. Mục 6.7 và Mục 6.8 dựng các số thực của một topos và thử ba định lý của giải tích. Mục 6.9 chứng minh định lý Diaconescu về tiên đề chọn.

## Mục tiêu

Sau chương này bạn có thể:

- diễn giải một công thức trong ngữ cảnh như một vật con, và chứng minh rằng phép thế là ảnh ngược;
- tính chân lý của một công thức tại một giai đoạn, trong một topos, trên một site và cho các tiền bó;
- suy dẫn các dãy suy diễn bằng các quy tắc trực giác có ngữ cảnh, và dùng tính đúng đắn để chứng minh các sự kiện về một topos bằng các phần tử;
- tính vật các số thực Dedekind cho các bó trên một không gian và cho các tiền bó;
- quyết định những định lý nào của giải tích đúng cho các bó trên một không gian, với một phản ví dụ khi một định lý không đúng;
- chứng minh rằng tiên đề chọn, dạng ngoại tại hay dạng nội tại, làm cho một topos là topos Boole.

## Kiến thức cần có

Từ Chương 1 bạn cần các sàng và phép kéo theo theo từng giai đoạn (@def:pshf-sieve, @prop:pshf-implication) và các topos tiền bó Boole (@thm:pshf-boolean). Từ Chương 3 bạn cần các toàn cấu của các bó (@thm:shfs-epi), các sàng đóng và các phép toán trên các bó con (@thm:shfs-classifier, @prop:shfs-subsheaves, @prop:shfs-quantifiers). Từ Chương 5 bạn cần các vật tập lũy thừa (@def:etop-topos), các ảnh (@thm:etop-image), tính ổn định của các toàn cấu và các ảnh (@lem:etop-epi-stable), đại số Heyting $\Omega$ (@prop:etop-internal-heyting, @thm:etop-boolean-forms), tính khớp (@prop:etop-exactness) và các hàm tử $\Sigma_f \dashv f^* \dashv \Pi_f$ (@thm:etop-pullback-functor). Từ F2 bạn cần suy diễn tự nhiên trực giác (@def:pnd-intuitionistic, @def:fnd-forall-rules, @def:fnd-exists-rules), và từ F6 bạn cần các bó trên một không gian và các bó hằng (@def:shv-sheaf, @prop:shv-constant). Các số thực như các lát cắt Dedekind có trong N1 (@def:reals-dedekind-cut).
