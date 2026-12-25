---
title: "Ghi chú"
source: content/N12-spectral-theory/10-schrodinger-operators/notes.md
source_hash: "7c7c9cbf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1885, Balmer khớp bốn vạch nhìn thấy được của hiđrô bằng một công thức duy nhất [@balmer1885], và trong bốn mươi năm không ai suy ra được công thức này từ cơ học. Năm 1925, Heisenberg thay các quỹ đạo bằng các bảng biên độ [@heisenberg1925]. Trong cơ học ma trận này, Pauli tìm ra các mức của hiđrô từ vectơ Runge-Lenz [@pauli1926], đó là tính toán ở @exr:schr-pauli1926. Schrödinger viết phương trình của mình dưới dạng một bài toán biến phân vào đầu năm 1926 và giải phương trình xuyên tâm của hiđrô trong cùng bài báo [@schrodinger1926a], theo con đường của @exr:schr-schrodinger1926a. Phần thứ tư của bài báo đưa thêm thời gian vào [@schrodinger1926]. Năm 1931, von Neumann chứng minh rằng dạng Weyl của các hệ thức giao hoán xác định vị trí và động lượng, sai khác một tương đương unita [@vonneumann1931]. Mehler đã tìm ra hàm sinh song tuyến tính của các đa thức Hermite từ năm 1866 [@mehler1866]. Lieb và Thirring chứng minh bất đẳng thức của họ năm 1975 và dùng nó để đưa ra một chứng minh ngắn cho tính ổn định của vật chất [@liebthirring1975].

## Đi tiếp từ đây

Chương 11 trình bày các iđêan vết, với $e^{-t\bar H}$ của @prop:schr-mehler-trace là một ví dụ, và định luật Weyl, mà @eq:schr-oscillator-multiplicity là một trường hợp tường minh. Chương 12 trình bày lý thuyết tán xạ, nghiên cứu phần phổ trong $[0, \infty)$ mà chương này không xét tới. Chương 7 của N9 có các hàm điều hòa cầu của $S^2$ với các đa thức Legendre, định lý cộng và chuỗi Laplace. Quyển dự kiến C39 Hệ lượng tử nhiều hạt bàn về tính ổn định của vật chất, với bất đẳng thức Lieb-Thirring được phát biểu trong @sec:schr-stability.

## Sách khác

[@reedsimon1975, Section X.2] chứng minh định lý Kato cho các nguyên tử, và [@reedsimon1978, Section XIII.13] chứng minh định lý Kato về các trị riêng dương. [@teschl2014, Chapters 7, 8 and 10] trình bày toán tử Schrödinger tự do, dao động tử bằng các phương pháp đại số và nguyên tử hiđrô bằng phép đưa về phần xuyên tâm. [@hall2013, Chapters 9, 11, 14 and 18] trình bày dao động tử bằng các toán tử bậc thang, định lý Stone-von Neumann, và hiđrô với vectơ Runge-Lenz. [@liebseiringer2010, Chapters 2 and 4] đi từ nguyên lý bất định tới bất đẳng thức Lieb-Thirring.

Mathlib có các đa thức Hermite `Polynomial.hermite` theo quy ước của lý thuyết xác suất, với `Polynomial.hermite_succ` và các hệ số tường minh; các đa thức $H_n$ của @sec:schr-ladder là $H_n(x) = 2^{n/2} He_n(\sqrt 2 \, x)$. Mathlib không có các hàm Hermite, không có dao động tử, không có các hàm điều hòa cầu và không có gì về nguyên tử hiđrô [@mathlib2026]. @exr:schr-lean-hermite tính $He_3$.
