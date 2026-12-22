---
title: "Không gian tiếp xúc và tính trơn"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/index.md
source_hash: "1956511a"
translator: agent
reviewed_by: ""
---


Một mặt trơn trong không gian có mặt phẳng tiếp xúc tại mọi điểm. Mặt nón $xz = y^2$ có mặt phẳng tiếp xúc tại mọi điểm trừ đỉnh. Tại đó có vô hạn đường thẳng của mặt nón cắt nhau, và các hướng của chúng sinh ra cả không gian (@fig:tspc-opening). Trong giải tích ta sẽ giải thích điều này bằng đạo hàm và giới hạn. Nhưng trường $k$ của ta có thể là bao đóng đại số của $\mathbb{F}_2$, nơi không có gì có giới hạn. Vậy khi đó mặt phẳng tiếp xúc là gì, và ta tìm những điểm không có mặt phẳng tiếp xúc như thế nào?

::: figure fig:tspc-opening {fig=g7-tspc-opening width=0.62}
Mặt nón $xz = y^2$ với mặt phẳng tiếp xúc tại một điểm $p$. Mặt phẳng này chứa cả đường thẳng của mặt nón đi qua $p$. Tại đỉnh $o$ không mặt phẳng nào khớp.
:::

Câu trả lời là đại số tuyến tính. Mỗi đa thức có một phần tuyến tính tại mỗi điểm, và không cần giới hạn nào để tìm nó. Các phần tuyến tính của những phương trình của một đa tạp $X$ tại $p$ cắt ra một không gian vectơ $T_pX$. Số chiều của nó không bao giờ nhỏ hơn số chiều của $X$ tại $p$. Những điểm mà hai con số này bằng nhau là các điểm trơn. A7 đã làm phần đại số của sự so sánh này trong vành địa phương của điểm. Ở đây nó trở thành hình học.

Phép đếm này cho kết quả chính của chương, định lý của Bertini: một siêu phẳng tổng quát cắt một đa tạp xạ ảnh trơn theo một đa tạp trơn. Chứng minh chạy được trong mọi đặc số. Một định lý thứ hai cùng loại, về các thớ tổng quát của một ánh xạ, chỉ đúng trong đặc số $0$. Ta sẽ thấy nó đổ vỡ ở đâu.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm không gian tiếp xúc của một đa tạp tại một điểm từ các phương trình của nó, và giải thích vì sao nó không phụ thuộc vào tọa độ;
- tính vi phân của một cấu xạ;
- tìm các điểm kỳ dị của một đa tạp trong mọi đặc số;
- dùng các tham số địa phương, chuỗi lũy thừa và giao hoành tại một điểm trơn;
- chứng minh rằng một thiết diện siêu phẳng tổng quát, và một siêu mặt tổng quát, là trơn;
- tìm đối ngẫu của một đường conic, và nói khi nào các thớ tổng quát của một ánh xạ là trơn.

## Kiến thức cần có

Từ cuốn sách này bạn cần bốn chương đầu.

- Chương 1: vành tọa độ, kéo lùi, tích.
- Chương 2: không gian xạ ảnh, iđêan thuần nhất, bao đóng xạ ảnh, mặt bậc hai.
- Chương 3: các đa tạp tựa xạ ảnh, các cấu xạ, ảnh đóng của một đa tạp xạ ảnh, vành địa phương của một điểm.
- Chương 4: số chiều, các giao, số chiều của thớ, mô hình siêu mặt của một đa tạp.

Từ A7 bạn cần Chương 11, với [[zariski-cotangent-space|không gian đối tiếp xúc]] $\mathfrak{m}/\mathfrak{m}^2$, [[regular-local-ring|các vành địa phương chính quy]] và [[jacobian-criterion|tiêu chuẩn Jacobi]]. Từ A2 bạn cần [[dual-space|không gian đối ngẫu]]. Các chứng minh cũng dùng cơ sở siêu việt (A5), bổ đề Nakayama (A6), và từ A7 địa phương hóa, mở rộng nguyên và định lý giao Krull.
