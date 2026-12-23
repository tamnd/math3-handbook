---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/10-ergodic-decomposition/notes.md
source_hash: "648dd749"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1932 của von Neumann về các toán tử trong cơ học mở đầu việc phân tích một hệ thành các phần ergodic [@vonneumann1932b]. Rokhlin chứng minh định lý cho các không gian Lebesgue, với các độ đo trên các phần của một phân hoạch [@rokhlin1949]. Bài tổng quan của Oxtoby xét trường hợp một không gian compact, trong đó các độ đo bất biến được nghiên cứu qua các hàm liên tục [@oxtoby1952]. Furstenberg đưa ra các phép nối và các hệ rời nhau năm 1967 [@furstenberg1967]. Trong bài báo đó ông chứng minh rằng các hệ có entropy $0$ chính là các hệ rời với mọi phép dịch Bernoulli, như de la Rue cho biết [@delarue2006].

## Đi tiếp đến đâu

Trong Chương 11, phép nối $\mu \times_{\mathcal{Y}} \mu$ phân định giữa hai loại mở rộng, và tích chập tìm ra một nhân tử nằm giữa $\mathcal{Y}$ và $\mathcal{B}$. Trong N45, cùng phép phân tích này viết một đại số toán tử qua các nhân tử, là các đại số không thể phân tích được nữa.

## Sách khác

Einsiedler và Ward trình bày các độ đo có điều kiện, các nhân tử và các phép nối [@einsiedler2011, Chapters 5 and 6]. Walters trình bày các độ đo bất biến của các ánh xạ liên tục [@walters1982, Chapter 6]. Furstenberg trình bày các độ đo trên các thớ cho định lý của ông [@furstenberg1981, Chapter 5]. Về các phép nối, hãy đọc Glasner [@glasner2003, Chapter 6], và nếu cần một bài tổng quan đầu tiên, hãy đọc de la Rue [@delarue2006]. Định lý Choquet là chủ đề của cuốn sách của Phelps [@phelps2001].

Mathlib có các độ đo có điều kiện của một σ-đại số trên một không gian Borel chuẩn dưới tên `ProbabilityTheory.condExpKernel` [@mathlib2026]. Ta không tìm thấy phân tích ergodic ở đó.
