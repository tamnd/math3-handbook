---
title: Ghi chú
source: content/C4-optimization/01-convex-sets/notes.md
source_hash: "2eaea063"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tập lồi trở thành một chủ đề riêng với H. Minkowski. Hình học các số của ông [@minkowski1896] nghiên cứu các điểm của một lưới trong một vật thể lồi có tâm, và nhận ra rằng mỗi vật thể như vậy là quả cầu đơn vị của một chuẩn. H. Weyl chứng minh năm 1935 rằng một nón hữu hạn sinh là một nón đa diện, nửa sau của @prop:cvxs-minkowski-weyl-bounded [@weyl1935].

C. Carathéodory chứng minh định lý của ông trong một bài báo về chuỗi lũy thừa, để mô tả tập các hệ số có thể có của chúng [@caratheodory1907]. E. Helly tìm ra định lý của ông về các điểm chung của các tập lồi năm 1913, nhưng J. Radon công bố trước [@radon1921], và ghi chú của chính Helly theo sau [@helly1923].

Các định lý luân phiên có trước cả thuật ngữ "lồi". P. Gordan chứng minh định lý của ông năm 1873, trong một bài báo về phương trình tuyến tính với hệ số thực [@gordan1873]. J. Farkas đến với bổ đề của ông từ cơ học, từ nguyên lý cân bằng của Fourier dưới các ràng buộc là bất đẳng thức. Ông công bố các phiên bản năm 1894 và 1898 và một chứng minh đầy đủ năm 1902 [@farkas1902]. J. Fourier đã mô tả phép khử biến khỏi các bất đẳng thức năm 1826 [@fourier1826], và T. Motzkin nghiên cứu lại nó trong luận án năm 1936 của ông [@motzkin1936]. Sau năm 1947 quy hoạch tuyến tính biến các kết quả này thành cốt lõi của một chủ đề mới. Cuốn sách của R. Rockafellar [@rockafellar1970] cho giải tích lồi hữu hạn chiều hình thức mà chương này đi theo.

Các thuật toán mới hơn. Phép chiếu lên đơn hình bằng sắp xếp đến từ các nghiên cứu về phương pháp dưới gradient [@held1974], và phương pháp cho bình phương tối thiểu không âm là của C. Lawson và R. Hanson [@lawson1974].

## Đi tiếp từ đây

Chương 2 nghiên cứu hàm lồi qua trên đồ thị của chúng, vốn là các tập lồi, và xây dựng hàm liên hợp và dưới gradient từ các siêu phẳng tựa của @thm:cvxs-supporting. Chương 3 biến @cor:cvxs-gordan thành các điều kiện Fritz John và @thm:cvxs-farkas thành các điều kiện Karush, Kuhn và Tucker. Chương 4 chứng minh đối ngẫu mạnh bằng cách tách hai tập lồi, như trong @prop:cvxs-disjoint-separation. Chương 5 được xây dựng trên @sec:cvxs-polyhedra: một bài toán quy hoạch tuyến tính có giá trị tối ưu thì có một đỉnh tối ưu, và phương pháp đơn hình đi từ đỉnh này sang đỉnh khác.

Phép chiếu của @sec:cvxs-projection là bước của phương pháp gradient chiếu ở Chương 6, và tính không giãn của nó cho tốc độ hội tụ. Chương 9 dùng nón bậc hai và nón các ma trận nửa xác định dương của @sec:cvxs-cones trong các bài toán mà phương pháp điểm trong giải, và tính tự đối ngẫu của chúng làm cho các bài toán đối ngẫu cùng loại. Chương 10 gặp lại phép chiếu dưới dạng ánh xạ gần kề của hàm chỉ thị của một tập lồi.

## Sách khác

R. Rockafellar [@rockafellar1970, Parts I to IV] trình bày đầy đủ tập lồi, phần trong tương đối, sự tách và các tập đa diện, với các định lý Carathéodory, Helly và Minkowski. S. Boyd và L. Vandenberghe [@boyd2004, Chapter 2] trình bày tập lồi và nón với nhiều ví dụ, bất đẳng thức suy rộng và nón đối ngẫu, và các định lý siêu phẳng tách và siêu phẳng tựa, theo ngôn ngữ mà các chương sau của cuốn sách này dùng.
