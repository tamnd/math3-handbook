---
title: "Ghi chú"
source: content/G6-riemann-surfaces/09-uniformization/notes.md
source_hash: "70a4e07a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1882, Klein và Poincaré đi tới niềm tin rằng mỗi mặt Riemann compact là thương của mặt cầu, mặt phẳng hoặc đĩa. Klein phát biểu một dạng của điều này trong một ghi chú ngắn [@klein1882]. Cả hai đều lập luận bằng một phương pháp liên tục theo các tham số của mặt và của nhóm, và không ai có một chứng minh đầy đủ. Năm 1883, Poincaré [@poincare1883] tiến xa hơn, tới một hàm giải tích đa trị bất kỳ $y$ của $x$. Ông viết $x$ và $y$ thành các hàm đơn trị của một biến thứ ba, nhưng cho phép có các điểm rẽ nhánh. Để làm việc này, ông dùng một mặt phủ đơn liên, một dãy vét cạn của nó và các hàm Green. Hilbert yêu cầu một lời giải đầy đủ trong bài toán thứ 22 trong danh sách các bài toán năm 1900 của ông.

Koebe và Poincaré đưa ra các chứng minh đầy đủ đầu tiên vào năm 1907. Ghi chú của Koebe [@koebe1907] được trình bày tại Göttingen vào tháng Năm. Ghi chú này lấy giới hạn của các ánh xạ từ các phần đơn liên của mặt, như trong @exr:unfm-exhaustion. Bài báo của Poincaré [@poincare1907] xuất hiện vào tháng Mười Một. Bài báo tìm thế vị bằng cách quét: một hàm được làm cho điều hòa lần lượt trên từng đĩa. Cách làm này gần với các phép hiệu chỉnh Poisson của chúng tôi và với @alg:unfm-discrete-perron. Cuốn sách của nhóm Henri Paul de Saint-Gervais [@saintgervais2016] đi qua các chứng minh này và các nỗ lực trước đó.

Perron [@perron1923] công bố phương pháp của ông cho bài toán Dirichlet vào năm 1923. Định lý Picard [@picard1879] có từ năm 1879, nên cũ hơn định lý đơn trị hóa.

## Đi tiếp từ đây

Chương 10 nghiên cứu các nhóm $\Gamma$ của các mặt hyperbolic. Chương này dựng các nhóm đó từ các đa giác trong đĩa, tính diện tích $2 \pi (2g - 2)$, và tìm nhóm của đường bậc bốn Klein. G3 chứng minh định lý Gauss-Bonnet, định lý mà Mục 9.8 dùng tới.

Có hai lựa chọn trong chứng minh của chúng tôi đáng được lưu ý. Sự tồn tại của hàm Green được quyết định bởi các hàm có năng lượng nhỏ và giá compact, nên hai trường hợp của chứng minh gắn với cùng một điều kiện. Trong trường hợp thứ hai, không cần một dãy vét cạn bằng các miền đơn liên, vì lưỡng cực của Mục 4.6 tồn tại trên toàn bộ mặt.

Trong Mathlib [@mathlib2026], chúng tôi tìm thấy các ánh xạ phủ `IsCoveringMap`, ví dụ `Complex.isCoveringMap_exp`, khoảng cách hyperbolic `UpperHalfPlane.cosh_dist` và bổ đề Schwarz `Complex.dist_le_dist_of_mapsTo_ball`. Ở đó cũng có các bổ đề đầu tiên của một chứng minh định lý ánh xạ Riemann. Chúng tôi không tìm thấy ở đó các hàm điều hòa dưới, hàm Green của một mặt, định lý Picard hay định lý đơn trị hóa.

## Sách khác

Donaldson [@donaldson2011] suy ra định lý từ một định lý tồn tại cho phương trình $\Delta \varphi = \rho$, trong đó $\rho$ là một $2$-dạng có tích phân bằng $0$. Ông chứng minh sự tồn tại bằng các phương pháp không gian Hilbert. Cuốn sách [@saintgervais2016] đưa ra nhiều chứng minh bằng ngôn ngữ hiện đại, trong đó có các chứng minh của Koebe và Poincaré, cùng với lịch sử của chúng.
