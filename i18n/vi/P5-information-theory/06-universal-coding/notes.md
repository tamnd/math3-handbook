---
title: "Ghi chú"
source: content/P5-information-theory/06-universal-coding/notes.md
source_hash: "3ab4d8a7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Mark Kac chứng minh bổ đề của mình về thời gian quay lại vào năm 1947 [@kac1947]. Peter Elias đưa ra các mã cho các số nguyên vào năm 1975 [@elias1975]. Jacob Ziv và Abraham Lempel công bố phương pháp với các con trỏ chỉ vào một cửa sổ vào năm 1977 [@zivlempel1977] và phương pháp với các cụm vào năm 1978 [@zivlempel1978]. Terry Welch sửa đổi phương pháp thứ hai vào năm 1984 [@welch1984].

R. Krichevsky và V. Trofimov nghiên cứu ước lượng với giá trị ban đầu $\frac12$ vào năm 1981 [@krichevskytrofimov1981]. Jorma Rissanen chứng minh cận dưới cho các lớp tổng quát vào năm 1984 [@rissanen1984]. Năm 1995, Frans Willems, Yuri Shtarkov và Tjalling Tjalkens công bố một phương pháp trộn các mô hình có ngữ cảnh với nhiều độ dài khác nhau [@willems1995]. Aaron Wyner và Jacob Ziv nối thời gian quay lại với entropy vào năm 1989 [@wynerziv1989]. D. Ornstein và B. Weiss chứng minh sự hội tụ với xác suất một vào năm 1993 [@ornsteinweiss1993].

## Đi tiếp từ đây

Chương 7 chỉ ra rằng, với một họ hữu hạn các nguồn, cái giá của việc không biết nguồn chính là dung lượng của một kênh. N16 xét thời gian quay lại cho các ánh xạ bảo toàn một độ đo, và ở đó bổ đề Kac là một định lý về các tập hợp. F5 nghiên cứu chương trình ngắn nhất cho một xâu riêng lẻ.

## Sách khác

Thomas Cover và Joy Thomas trình bày các mã phổ dụng và cả hai phương pháp Lempel-Ziv trong Chương 13 [@coverthomas2006]. Yury Polyanskiy và Yihong Wu trình bày các mã phổ dụng và ý tưởng dùng con trỏ chỉ về quá khứ trong Chương 13 [@polyanskiywu2025]. Paul Shields trình bày entropy, thời gian quay lại và các mã cho các nguồn ergodic tổng quát bằng các phương pháp của lý thuyết ergodic [@shields1996].

## Lean

Mathlib có hàm beta với tên `Complex.betaIntegral` và phân phối nhị thức với tên `ProbabilityTheory.binomial` [@mathlib2026]. Chúng tôi không tìm thấy ở đó ước lượng Krichevsky-Trofimov, phép tách Lempel-Ziv và các định lý về chúng. @exr:lziv-lean-order chứng minh một phần nhỏ.
