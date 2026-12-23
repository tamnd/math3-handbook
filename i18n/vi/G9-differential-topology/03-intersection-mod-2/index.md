---
title: "Bậc và số giao modulo 2"
source: content/G9-differential-topology/03-intersection-mod-2/index.md
source_hash: "d01c22d7"
translator: agent
reviewed_by: ""
---

Hãy vẽ hai đường cong đóng trên một tờ giấy. Nếu ở mỗi điểm chung hai đường cong đều cắt qua nhau, số giao điểm là số chẵn. Hãy vẽ chúng trên một mặt xuyến, khi đó có thể có đúng một giao điểm, như @fig:mint-opening cho thấy. Bạn có thể uốn cả hai đường cong trên mặt xuyến tùy ý, nhưng luôn còn lại một giao điểm. Tính chẵn lẻ này biết gì về mặt, và điều gì còn lại của nó trong những số chiều mà không ai vẽ được?

::: figure fig:mint-opening {fig=g9-mint-opening width=1.0}
(a) Hai đường cong đóng trong mặt phẳng với sáu giao điểm. (b) Một kinh tuyến và một vĩ tuyến của một mặt xuyến, với một giao điểm. (c) Cùng mặt xuyến đó, biểu diễn bằng một hình vuông có các cạnh đối được dán với nhau. Vĩ tuyến, ở đây bị uốn cong, cắt kinh tuyến ba lần.
:::

Chương này đếm các điểm của một giao hoành theo modulo 2. Kết quả đếm không thay đổi khi ta biến dạng các ánh xạ, nên nó có thể chứng minh rằng một đối tượng nào đó không thể được đẩy ra khỏi chỗ của nó, không thể được lấp đầy hay không thể được tách rời. Phép đếm này không cần định hướng, và nó dùng được cả trong dải Möbius và trong mặt phẳng xạ ảnh.

## Mục tiêu

Sau chương này bạn có thể:

- tính số giao modulo 2 của một ánh xạ với một đa tạp con, từ một hình vẽ bất kỳ trong đó chúng hoành với nhau;
- dùng một số lẻ để chứng minh rằng một ánh xạ không mở rộng được, hoặc một không gian không co rút được;
- dựa vào một con số để xác định một đường cong trong một mặt có phải là đường cong một phía hay không, và đếm các không điểm chung của các đa thức theo modulo 2;
- chứng minh rằng một siêu mặt cắt một đa tạp đơn liên thành đúng hai phần;
- chứng minh định lý Borsuk-Ulam bằng phép đếm, và chia đôi $n$ tập trong $\mathbb{R}^n$ bằng một siêu phẳng;
- viết một chương trình chính xác để xác định một điểm có nằm bên trong một lưới tam giác hay không.

## Kiến thức cần có

Từ Chương 2 bạn cần các nghịch ảnh trong @thm:trnv-preimage-boundary, định lý xấp xỉ cùng với hệ quả của nó về các đồng luân trơn (@thm:trnv-whitney-approximation, @cor:trnv-smooth-homotopy), các định lý về tính hoành (@thm:trnv-homotopy, @cor:trnv-fixed-boundary) và ống của một đa tạp con compact (@lem:trnv-compact-tube). Từ G4 bạn cần các đa tạp compact có số chiều 1 (@prop:pou-one-manifolds), [[mod-2-degree|bậc modulo 2]] (@def:pou-mod2-degree) và các [[vector-bundle|phân thớ vectơ]] (@def:vbd-vector-bundle). Từ G5 bạn cần các không gian [[simply-connected-space|đơn liên]] và các [[covering-space|không gian phủ]] (@def:covr-covering).
