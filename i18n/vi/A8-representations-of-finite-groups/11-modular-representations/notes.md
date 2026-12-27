---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/11-modular-representations/notes.md
source_hash: "ddf4c250"
translator: agent
reviewed_by: ""
---

## Lịch sử

Richard Brauer xây dựng lý thuyết biểu diễn modular từ những năm 1930 trở đi [@curtis1999]. Cùng với Cecil Nesbitt, ông viết bài báo “On the modular characters of groups” [@brauernesbitt1941], nghiên cứu các đặc trưng của chương này. Curtis kể lại câu chuyện về Frobenius, Burnside, Schur và Brauer, cùng lý thuyết modular của Brauer [@curtis1999].

## Đi tiếp từ đây

A26 Biểu diễn của các nhóm hữu hạn kiểu Lie tiếp tục với các khối, các nhóm khuyết và các định lý chính của Brauer.

Trong Mathlib [@mathlib2026], định lý Maschke là `MonoidAlgebra.Submodule.exists_isCompl`, với giả thiết `NeZero (Nat.card G : k)`, đúng là điều không còn đúng ở đây. Đẳng thức $(x + y)^p = x^p + y^p$ là `add_pow_char`, và $p = 0$ trong $\mathbb{Z}/p$ là `ZMod.natCast_self`. @prop:modr-cyclic-p, @thm:modr-number-simples, @thm:modr-cdc và @thm:modr-defect-zero chưa có trong Mathlib.

## Sách khác

[@serre1977, Part III] chứng minh @thm:modr-brauer-nesbitt, @thm:modr-cdc và sự tồn tại của các dàn, bằng các vành định giá rời rạc đầy đủ. [@webb2016] trình bày các môđun xạ ảnh, các đặc trưng Brauer, các ma trận $D$ và $C$, và các khối, với nhiều ví dụ nhỏ. [@alperin1986] bắt đầu từ căn và đi tới các đỉnh, các nguồn, tương ứng Green và các nhóm khuyết.
