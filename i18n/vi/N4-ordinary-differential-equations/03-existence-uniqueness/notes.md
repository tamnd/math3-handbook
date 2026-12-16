---
title: Ghi chú
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/notes.md
source_hash: "91b68edf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ernst Hairer, Syvert Nørsett và Gerhard Wanner kể lại lịch sử ban đầu của các định lý tồn tại [@hairer1993, Chapter I]. Augustin-Louis Cauchy đã chứng minh trong các bài giảng của mình rằng các đa giác Euler hội tụ tới một nghiệm, và các chứng minh tồn tại sau này đều bắt nguồn từ chứng minh của ông.

Émile Picard đưa ra phương pháp xấp xỉ liên tiếp trong một công trình dài năm 1890 về phương trình đạo hàm riêng [@picard1890]. Mỗi xấp xỉ là tích phân của vế phải dọc theo xấp xỉ trước đó, như trong @thm:exu-picard-lindelof. Picard chứng minh sự hội tụ trên một khoảng mà độ dài còn bị giới hạn bởi nghịch đảo của hằng số Lipschitz. Ernst Lindelöf chỉ ra trong một ghi chú ngắn năm 1894 rằng giới hạn này là không cần thiết, và một chú thích của ghi chú nói rằng Ivar Bendixson đã tìm ra cùng kết quả đó năm 1893 [@lindelof1894]. @exr:exu-lindelof-paper đi theo lập luận của ông.

Giuseppe Peano chứng minh năm 1890 rằng một hệ có vế phải liên tục thì có một nghiệm, không cần điều kiện Lipschitz, và ông chỉ ra rằng nghiệm không nhất thiết duy nhất [@peano1890]. William Osgood chứng minh sự tồn tại cho một phương trình có vế phải liên tục năm 1898, bằng một phương pháp khác, và trong cùng bài báo đó ông đưa ra điều kiện yếu hơn cho tính duy nhất mà @thm:exu-osgood phát biểu [@osgood1898].

## Đi tiếp từ đây

Chương 4 chứng minh rằng dòng của @def:exu-flow liên tục, và thuộc lớp $C^1$ khi trường thuộc lớp đó, nhờ bất đẳng thức Grönwall, và nó chứng minh công thức Liouville cho diện tích trong @fig:exu-flow-map. Chương này cũng chặn sai số của các phương pháp số, những phương pháp mà @pit:exu-numerics-nonunique đã cảnh báo về kết quả của chúng. Chương 5 dùng @prop:exu-linear-growth để chỉ ra rằng các nghiệm của hệ tuyến tính hệ số biến thiên sống trên toàn bộ khoảng của các hệ số. Chương 9 tuyến tính hóa một hệ tại một điểm cân bằng, và Chương 10 xây dựng dựa trên @exr:exu-sublevel: một hàm giảm dọc theo các nghiệm chứng minh tính ổn định. Chương 11 nghiên cứu các quỹ đạo trong mặt phẳng, với các tích phân đầu cho con lắc và cho mô hình vật săn mồi và con mồi, và Chương 12 nghiên cứu các tập giới hạn của quỹ đạo. N10 nghiên cứu dòng như các hệ động lực.

## Sách khác

[@teschl2012, Chapter 2] chứng minh định lý Picard và Lindelöf, phần mở rộng tới nghiệm cực đại và định lý Peano, và [@teschl2012, Chapter 6] định nghĩa dòng, quỹ đạo và tập bất biến. [@hirsch2013, Chapter 7] trình bày sự tồn tại, tính duy nhất và dòng cho hệ phi tuyến, và [@hirsch2013, Chapter 17] trình bày các chứng minh. [@hairer1993, Chapter I] trình bày lý thuyết tồn tại cổ điển cùng với lịch sử của nó. Trong Mathlib, một trường thỏa các giả thiết của định lý địa phương là `IsPicardLindelof`, và `IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt` cho nghiệm trên khoảng. Tính duy nhất là `ODE_solution_unique`, với các biến thể `ODE_solution_unique_of_mem_Icc` và `ODE_solution_unique_univ`. Một ánh xạ Lipschitz địa phương trên một tập được phát biểu bằng `LipschitzOnWith`. Một dòng là cấu trúc `Flow`, với luật nhóm `Flow.map_add`, và `Flow.orbit` và `IsInvariant` là quỹ đạo và tập bất biến. Mathlib chưa có nghiệm cực đại, chưa có định lý về việc rời khỏi các tập compact và chưa có điều kiện Osgood [@mathlib2026].
