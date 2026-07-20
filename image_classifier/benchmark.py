from trainer.callbacks import (
    EarlyStopping,
    ModelCheckpoint,
)

early = EarlyStopping()

print(early.should_stop(0.80))
print(early.should_stop(0.82))
print(early.should_stop(0.81))
print(early.should_stop(0.80))