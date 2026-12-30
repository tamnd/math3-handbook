---
title: "Ghi chú"
source: content/A18-noncommutative-rings/04-goldie-theorem/notes.md
source_hash: "4870136f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1958, A. W. Goldie chứng minh rằng một vành nguyên tố thỏa các điều kiện dây chuyền tăng trên các linh hóa tử và không có tổng trực tiếp vô hạn của các iđêan một phía thì có một vành các thương. Vành này là một vành ma trận trên một vành chia [@goldie1958]. Năm 1960, ông mở rộng định lý cho các vành nửa nguyên tố, với vành các thương nửa đơn [@goldie1960]. L. Lesieur và R. Croisot xét các vành nguyên tố Noether trái trong một bài báo năm 1959, và bài báo của họ trích dẫn công trình của Goldie [@lesieurcroisot1959]. Théorème 12 của họ nói rằng vành các thương trái là bao nội xạ của vành. C. Faith và Y. Utumi công bố bài báo của họ về các vành nguyên tố Noether năm 1965 [@faithutumi1965]. Năm 1966, L. W. Small xác định khi nào một vành Noether có một vành các thương Artin [@small1966], và P. F. Smith phát biểu định lý này trong một bài báo năm 1972 về các vành các thương Artin hai phía [@smith1972]. Nhờ vành các thương, định lý Artin và Wedderburn nay mô tả các vành nửa nguyên tố Noether.

## Đi tiếp từ đây

Chương 5 nghiên cứu các vành nguyên thủy, và các vành này là nguyên tố. Chương 9 chứng minh định lý Posner: một vành nguyên tố thỏa một đồng nhất thức đa thức là một vành Goldie, và ta có thể chọn các mẫu số của nó trong tâm. [@bavula2015] cho bốn tiêu chuẩn mới để một vành có một vành các thương trái nửa đơn. Một tiêu chuẩn dùng các iđêan nguyên tố tối tiểu $P$ và đòi hỏi mỗi $R/P$ là Goldie trái, gần với @prop:gold-minimal-primes.

## Sách khác

[@goodearlwarfield2004, Chapters 5 and 6] trình bày các môđun con cốt yếu, chiều đều và định lý Goldie theo thứ tự của chương này. [@mcconnellrobson2001, Chapter 2] trình bày định lý với các phần tử chính quy và iđêan suy biến, và định lý Small. [@lam1999, Sections 6 and 11] trình bày chiều đều và định lý từ phía các vành các thương. Mathlib có `OreLocalization` và `IsSemisimpleRing`, nhưng phiên bản mà chúng tôi trích dẫn không có chiều đều và không có vành Goldie [@mathlib2026].
