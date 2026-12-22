---
title: "Ghi chú"
source: content/G6-riemann-surfaces/10-fuchsian-groups/notes.md
source_hash: "baedc5c6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré đặt tên các nhóm Fuchs theo Lazarus Fuchs, người có công trình về phương trình vi phân đã dẫn Poincaré tới các nhóm này. Bài báo dài năm 1882 của ông [@poincare1882] nghiên cứu chúng như các nhóm chuyển động của mặt phẳng hyperbolic và chứa định lý về đa giác. Klein đã gặp một nhóm như vậy từ trước. Bài báo của ông về phép biến đổi bậc bảy [@klein1879] vẽ mặt có giống $3$ với $168$ tự đẳng cấu từ $336$ tam giác. Fricke và Klein đã viết một chuyên luận hai tập về đề tài này. Tập thứ nhất [@frickeklein1897] trình bày hình học của các nhóm, các đa giác chính tắc và các tham số của chúng.

Siegel [@siegel1945] đã chứng minh vào năm 1945 rằng $\frac{\pi}{21}$ là diện tích nhỏ nhất. Ông nhận xét rằng phép tính của ông giống phép tính cho cận Hurwitz, như trong Mục 10.5.

Con số $3g - 3$ là của Riemann. Teichmüller [@teichmuller1940] đã biến nó thành một định lý về một không gian các mặt được đánh dấu. Bài tổng quan [@acampo2016] theo dõi lịch sử này. Văn bản của Fenchel và Nielsen [@fenchelnielsen2003] đã được trích dẫn trong nhiều thập kỷ trước khi được in vào năm 2003.

## Đi tiếp từ đây

T7 nghiên cứu các dạng modula với mọi trọng số và các toán tử Hecke của chúng, trên các đường cong của Mục 10.6. G31 thay nửa mặt phẳng bằng không gian hyperbolic có số chiều $3$, nơi các nhóm rời rạc là các nhóm Klein. G15 nghiên cứu các đa tạp phức có số chiều cao hơn.

Hai chứng minh trong chương này đáng được nhận xét. Chứng minh định lý Poincaré dán các bản sao của đa giác bằng một nhóm trừu tượng, nên nó đồng thời cho các quan hệ của nhóm. Với các đa giác có đỉnh ở vô cực, cần thêm một điều kiện, và ta chỉ phát biểu trường hợp đó. Chứng minh rằng $j$ tách các quỹ đạo dùng phương trình vi phân của $\wp$ thay cho một tích phân đường.

Trong Mathlib [@mathlib2026], chúng tôi tìm thấy miền modula `ModularGroup.fd` với định lý `ModularGroup.exists_smul_mem_fd`, các nhóm `CongruenceSubgroup.Gamma0` và `CongruenceSubgroup.Gamma`, một khái niệm tổng quát về miền cơ bản `MeasureTheory.IsFundamentalDomain`, cùng `ModularForm` và `CuspForm`. Chúng tôi không tìm thấy ở đó miền Dirichlet, định lý đa giác Poincaré, công thức diện tích hay công thức giống.

## Sách khác

Katok [@katok1992] là một giáo trình ngắn về nhóm Fuchs, còn Beardon [@beardon1983] là một giáo trình dài hơn về các nhóm rời rạc của các phép biến đổi Möbius. Diamond và Shurman [@diamond2005] trình bày các đường cong modula và dạng modula. Tuyển tập [@levy1999] viết về đường bậc bốn Klein.
