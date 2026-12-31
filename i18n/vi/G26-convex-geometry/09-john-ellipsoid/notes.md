---
title: "Ghi chú"
source: content/G26-convex-geometry/09-john-ellipsoid/notes.md
source_hash: "70a01c0c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ball mở đầu bài báo của ông về các hình tròn trong một tứ diện đều bằng định lý năm 1948 của Fritz John [@john1948]: mỗi vật thể lồi chứa đúng một ellipsoid có thể tích lớn nhất. Ông phát biểu điều kiện của @thm:jhne-john với các điểm tiếp xúc và các trọng số. Ông chứng minh rằng các hình tròn lớn nhất trong một tứ diện đều nằm trong các mặt của nó, bằng một chứng minh có liên hệ chặt chẽ với định lý John [@ball1992].

Ball chứng minh các cận của Mục 9.6 trong bài báo của ông về tỉ số thể tích [@ball1991]. Các Định lý 1 và 2 của ông cho một ảnh afin có diện tích mặt không quá diện tích mặt của một đơn hình đều hay của một hình lập phương có cùng thể tích. Ông kết hợp định lý John với một bất đẳng thức năm 1976 của Brascamp và Lieb, ở một dạng chuẩn mà ông đã đưa ra trong một bài báo trước đó. Bổ đề 5 của ông là @thm:jhne-brascamp-lieb, và chứng minh của @thm:jhne-ball-general theo phép nâng của ông lên $\mathbb{R}^{n+1}$. Ball lấy căn bậc $n$ trong tỉ số thể tích, còn sách này thì không.

Ở cuối Mục 1 của bài báo, Ball nhận xét rằng một dạng ngược của bất đẳng thức Brascamp-Lieb cho các cận của thể tích của ellipsoid nhỏ nhất bao quanh một vật thể. Trong các vật thể đối xứng, đa diện chữ thập là vật thể cực biên, và trong mọi vật thể, đơn hình là vật thể cực biên. Barthe đã chứng minh dạng ngược này [@barthe1998]. Định lý 5 của ông chứa cả @thm:jhne-brascamp-lieb và bất đẳng thức của @exr:jhne-barthe-reverse, và Mệnh đề 9 của ông là phần 1 của @lem:jhne-determinant. Ông viết rằng phương pháp của ông cũng cho một chứng minh mới của bất đẳng thức Brascamp-Lieb. Trong một chiều, phương pháp này dùng các ánh xạ đơn điệu, như Mục 9.5, và cho các không gian con, nó dùng các ánh xạ của Brenier và McCann. Mệnh đề 10 của ông giải quyết các trường hợp dấu bằng: một vật thể đối xứng có tỉ số thể tích của hình lập phương là một hình hộp, và một vật thể có tỉ số thể tích của đơn hình đều là một đơn hình.

Bài báo năm 1996 của Khachiyan về phép làm tròn đa diện lồi có tên *Rounding of polytopes in the real number model of computation* [@khachiyan1996]. Tao, Zhang và Lu mô tả phương pháp của Mục 9.7, với điểm bắt đầu $\alpha_i = 1/m$ và cùng độ dài bước, là phương pháp Frank-Wolfe với điểm bắt đầu của Khachiyan [@taozhanglu2017]. Mục 9.7 viết đầy đủ chứng minh, với các hằng số riêng của nó.

## Đi tiếp từ đây

Mục 10.5 dùng tính duy nhất của ellipsoid John. Nếu với mỗi hướng có một phép đối xứng afin đảo ngược hướng đó và biến một vật thể thành chính nó, thì vật thể đó là một ellipsoid. Khoảng cách Banach-Mazur và tỉ số thể tích dẫn đến lý thuyết địa phương của các không gian định chuẩn, nơi Ball dùng chúng cho các không gian con của $L_p$ [@ball1991].

Trong Mathlib [@mathlib2026], các ma trận xác định dương là `Matrix.PosDef`, và `Matrix.det` là định thức. Các ma trận $u u^T$ là `Matrix.vecMulVec u u`, bất đẳng thức có trọng số giữa trung bình cộng và trung bình nhân là `Real.geom_mean_le_arith_mean_weighted`, và bất đẳng thức Hölder cho tích phân là `ENNReal.lintegral_mul_le_Lp_mul_Lq`. Mathlib không có ellipsoid có thể tích lớn nhất hay nhỏ nhất, không có phân tích John và không có bất đẳng thức Brascamp-Lieb.

## Sách khác

Các bài giảng của Barvinok [@barvinok2010] xấp xỉ một vật thể lồi bằng một ellipsoid trong Mục 30, và trình bày tỉ số thể tích cùng các không gian con gần Euclid trong Mục 35.
