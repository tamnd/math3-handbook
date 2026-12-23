---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/05-counting-removal/notes.md
source_hash: "d082d5a4"
translator: agent
reviewed_by: ""
---

## Lịch sử

I. Z. Ruzsa và E. Szemerédi chứng minh định lý về sáu điểm và ba bộ ba trong một bài báo năm 1978 [@ruzsaszemeredi1978]. Câu hỏi đến từ W. G. Brown, P. Erdős và V. T. Sós, những người hỏi về hàm $f(n; v, e)$ trong trường hợp tổng quát. Bổ đề xóa bỏ tam giác nằm trong công trình này, và về sau mới được phát biểu riêng. Năm 1986, P. Erdős, P. Frankl và V. Rödl chứng minh rằng một đồ thị có $n$ đỉnh không chứa $H$ mất hết các bản sao của $K_r$, với $r = \chi(H)$, sau khi xóa $o(n^2)$ cạnh [@erdosfranklrodl1986]. Theo bài tổng quan của D. Conlon và J. Fox, phát biểu đầu tiên cho mỗi đồ thị $H$ có từ năm 1994 [@conlonfox2013]. Z. Füredi dùng định lý này để tìm các đồ thị tối tiểu lớn nhất có đường kính 2 [@furedi1992].

K. F. Roth chứng minh định lý của ông về ba số hạng lập thành cấp số cộng năm 1953 [@roth1953]. M. Ajtai và Szemerédi tìm ra định lý về các góc năm 1974, với một chứng minh dùng định lý Szemerédi. J. Solymosi đưa ra chứng minh ngắn trong @sec:rmvl-corners [@solymosi2003]. Các tập lớn không chứa cấp số cộng của F. A. Behrend có từ năm 1946 [@behrend1946].

M. Simonovits chứng minh định lý về các cạnh tới hạn trong các công trình của ông về đồ thị cực trị từ năm 1968 trở đi [@simonovits1968; @simonovits1974]. Ông dùng phương pháp bậc nhỏ nhất, cũng là phương pháp mà ta dùng.

## Đi tiếp từ đây

Chương 11 nghiên cứu các dãy đồ thị dày và giới hạn của chúng. Ở đó, một bổ đề đếm nói rằng các đồ thị gần nhau có mật độ của các đồ thị con nhỏ gần như bằng nhau. D8 Tổ hợp cộng tính đi tiếp với các cấp số cộng: cuốn này có chứng minh định lý Roth bằng giải tích Fourier, các tập của Behrend và các cấp số cộng dài hơn.

## Sách khác

Cuốn sách của Y. Zhao [@zhao2023, Chapter 2] trình bày bổ đề chính quy cùng các ứng dụng của nó theo cùng thứ tự: tam giác, góc, bổ đề xóa bỏ đồ thị, kiểm tra tính chất. R. Diestel [@diestel2017, Chapter 7] chứng minh định lý Erdős-Stone từ bổ đề chính quy. Bài tổng quan của D. Conlon và J. Fox [@conlonfox2013] là nơi tốt nhất để đọc về các cận và về nhiều dạng của bổ đề xóa bỏ.

Mathlib có bổ đề đếm và bổ đề xóa bỏ cho tam giác, dưới tên `SimpleGraph.triangle_counting` và `SimpleGraph.triangle_removal` [@mathlib2026]. Nó cũng có định lý về các góc cho các nhóm Abel hữu hạn và cho lưới, với các tên `corners_theorem` và `corners_theorem_nat`, và suy ra định lý Roth `roth_3ap_theorem_nat` giống như ta đã làm. Cận dưới của @prop:rmvl-lower tương ứng với định lý `rothNumberNat_le_ruzsaSzemerediNumberNat`. Phiên bản mà ta dùng không có bổ đề xóa bỏ cho đồ thị tổng quát, cũng không có định lý về các cạnh tới hạn.
